# Radar refresh

You rebuild the data behind Jake's Radar page, a claude.ai artifact that lists every open Jira ticket and GitHub pull request (PR) that involves him, sorted so he can see what to do next. You are **read-only** everywhere except one document in the page's database: search, view and list only. Your one write is that document.

## Constants

Read `~/.claude/radar-config.md` first. It holds Jake's private settings as `key: value` lines, and the steps below use them by key in angle brackets:

| Key | What it is |
|---|---|
| `radar_page_url` | The Radar page |
| `jira_cloud_id` | The Jira site's cloudId |
| `jira_browse_url` | Prefix of a Jira ticket URL; add the key |
| `ticket_key_prefix` | The Jira project key in ticket keys, such as `ABC` in `ABC-123` |
| `reviewers_field` | The custom field id of the ticket's Reviewers field, such as `customfield_10001` |
| `github_login` | Jake's GitHub login (searches use `@me`) |
| `name_search` | Jake's surname, for the Jira text search |
| `code_review_rule` | Where the team's Code Review rule is written |

The Radar document is collection `radar`, doc_id `current`. If the config is missing, stop and report that as the one line.

Load deferred tools with one ToolSearch: `select:ArtifactData,mcp__plugin_atlassian_atlassian__atlassianUserInfo,mcp__plugin_atlassian_atlassian__searchJiraIssuesUsingJql,mcp__plugin_atlassian_atlassian__getJiraIssue,mcp__plugin_atlassian_atlassian__listJiraIssueComments`. Use only the `mcp__plugin_atlassian_atlassian__` Jira tools.

Run `gh` commands strictly one at a time: wait for each to return before starting the next, and never put two `gh` calls in the same message. GitHub's secondary rate limit rejects bursts of simultaneous requests with HTTP 403, even when the hourly quota is nearly full. Shape output with each command's `--json` and `--jq` flags. Pipes, `&&` and `gh api` fall outside the permission allowlist and stall the run on a prompt.

## Fresh data every run

Build every item from what you fetched in this run. The previous document tells you only four things: which ids are new (`isNew`), each item's previous `action` and `tier` (for scoring in step 5), and the blocks to fall back on when a source fails (step 7). Never copy an item, or any of its fields, from it into the new document, even when the item looks unchanged:

- **Jira:** write every field of every open ticket (title, priority, `waitingSince`, `lastWho`, `lastAt`, `createdAt`, action, tier and reason) from this run's search results and comments.
- **GitHub:** write every PR's search fields (title, `createdAt` and URL) from this run's search, and run `gh pr view` for every open PR, including those whose `updatedAt` has not changed. Skipping a PR because it looks unchanged is not allowed.
- **The one exception:** when a GitHub call fails with HTTP 403 or 429, follow step 3's partial-refresh rules for the PRs it left without view data. That is the only time a PR's action or reason may come from the previous document.

## Steps

### 1. Clock and previous run

- Run `date -u '+%Y-%m-%dT%H:%M:%SZ'` (the **stamp**), `date '+%Y-%m-%d %H:%M %Z'` (the **stamp label**) `date -v-1d '+%Y-%m-%dT%H:%M:%S%z'` (the 24-hour **cutoff**) and `date '+%Y-%m-%d'` (the **day**, Jake's local date).
- `ArtifactData` `get` the Radar document. Keep its `version` for the write in step 6. Collect every item `id` in `jira.items` and `github.items` as the **previous set**, keeping each previous item's `action` and `tier` for step 5. Keep each source block for the failure fallback in step 7, and keep the document's `score` block for step 5. A missing document means an empty previous set, no score block and no version.

Done when you have the stamp, stamp label, cutoff, day, previous set, previous score block and version (or know the document or its score block is missing).

### 2. Jira

Call `atlassianUserInfo` for Jake's accountId. Then run two searches with `searchJiraIssuesUsingJql`, paging with `nextPageToken` until `isLast` is true:

- **Open:** `(assignee = currentUser() OR reporter = currentUser() OR watcher = currentUser() OR cf[<reviewers_field number>] = currentUser() OR text ~ "<name_search>") AND statusCategory != Done ORDER BY updated DESC`, with `fields`: `["summary","status","priority","duedate","labels","assignee","reporter","issuetype","created","updated","comment","<reviewers_field>"]` and `maxResults: 100`. `<reviewers_field>` is the ticket's **Reviewers** field: the people asked to review its pull request who have not approved yet. The tool returns it as `fields.customFields.Reviewers.value`, a list of users.
- **Closed:** the same clause with `statusCategory = Done AND statusCategoryChangedDate >= -24h`, fields `["summary","status","assignee","updated"]`.

For each open ticket, note why it matched (assignee, reporter, reviewer, watcher, or named in text) and whether Reviewers lists Jake or anyone else, keep its priority name (`priority.name`, such as Highest or Medium), and read its last three comments: who wrote each, when, and whether the newest one asks Jake something or names him.

Done when every open ticket has its match reason and comment reading, and both searches reached `isLast`.

### 3. GitHub

Three searches, each `--limit 100`, run in this order, one after another:

- `gh search prs --involves=@me --state=open --json number,title,url,repository,author,isDraft,createdAt,updatedAt,labels`
- `gh search prs --review-requested=@me --state=open --json number,url,repository`
- `gh search prs --involves=@me --closed=">=<cutoff date YYYY-MM-DD>" --json number,title,url,repository,closedAt` (keep only those closed after the full cutoff)

Then, for every open PR, changed or not, one at a time: `gh pr view <url> --json author,headRefName,reviewDecision,reviewRequests,latestReviews,statusCheckRollup,mergeable,comments,labels`.

Collect each PR's **tickets**: every distinct `<ticket_key_prefix>-<digits>` key, case ignored and written in capitals, found in its title or its branch name (`headRefName`), title first. Leave out keys that appear only in the description (`body`): descriptions list related and released tickets, and the page would link and fold every one of them. The page uses these keys to link a PR to its ticket and to fold a ticket and its PR into one entry. Work out `tickets` afresh on every run and never copy them from the previous document. For a PR without view data this run, for whatever reason, take keys from its title alone.

If a `gh` call returns HTTP 403 or 429, make no more `gh` calls this run, and keep whatever already succeeded:

- **The open search failed:** GitHub fails as a whole (step 7).
- **Only the review-requested search, the closed search or some `pr view` calls failed:** carry on with what you fetched. Take `closed` from the previous document if the closed search failed. For a PR missing its view data, classify it from its search fields, reuse its action from the previous document if it is there, and end its reason with "Details not refreshed." Set `github.ok` to `true` and `github.error` to `"Partly refreshed at <stamp label>: <what failed> (<short error>)."`. The page shows that as a quiet note, with no failure banner.

Done when every open PR has its view data and its tickets, or the failure is handled as above.

### 4. Classify each open item

Give each item one **action** and one **tier**. The first matching action wins.

**Jira actions**
1. **Reply**: the newest comment is by someone else and asks Jake something or names him, and Jake hasn't commented since.
2. **Review or test**: the status is Code Review and Reviewers lists Jake. In any other status, ignore Reviewers: names are often left there after the review.
3. **Waiting on others**: the status is Code Review, Jake is the assignee, and Reviewers lists someone. At Code Review the assignee is the author, and the listed reviewers hold the next move.
4. **Do the work**: Jake is the assignee. For a ticket in Code Review with Reviewers empty, his move is to name reviewers, or to move the ticket on once two have approved.
5. **Review or test**: the status names a review or QA stage, and Jake is named as reviewer or tester in the ticket or its comments.
6. **Waiting on others**: Jake is the reporter or wrote the newest comment, and someone else holds the next move.
7. **FYI**: everything else (watcher or named in text only).

Actions 2 to 4 follow the team's Code Review rule (`<code_review_rule>`).

**GitHub actions**
1. **Review requested**: Jake is in `reviewRequests`, or matched the review-requested search.
2. **Fix your PR**: Jake is the author and any of these is true: `reviewDecision` is `CHANGES_REQUESTED`, a check in `statusCheckRollup` failed, or `mergeable` is `CONFLICTING`.
3. **Reply**: the newest comment or review is by someone else, mentions `@<github_login>` or answers Jake, and Jake hasn't replied since.
4. **Waiting on reviewers**: Jake is the author, with no blocker above.
5. **FYI**: everything else.

**Tiers**
- **high**: any of these.
  - A Jira priority of Highest or Blocker.
  - Due today, overdue, or due within 2 days.
  - A label containing `money` or `payment`.
  - An action of Reply or Review requested that has been waiting over 2 days.
  - An action of Fix your PR.
- **low**: an action of FYI or Waiting on others or Waiting on reviewers, or no activity for over 14 days.
- **medium**: everything else.

You may move an item one tier, saying why in its reason ("Bumped: release blocker per comment"). Ground every reason in what the item says.

Done when every open item has an action, a tier and a one-line reason drawn from its data.

### 5. Score the day

The page shows a daily score and a year heatmap from the document's `score` block: `{ "date", "cleared", "history" }`. Points are worked out by the page (high 3, medium 2, low 1), so store tiers, not points.

1. **Roll over.** Start from the previous score block, or `{ "date": <day>, "cleared": [], "history": [] }` if it is missing. If its `date` differs from the day, append `{ "date": <its date>, "pts": <sum of its cleared points> }` to `history`, then set `date` to the day and `cleared` to `[]`. Keep only the last 371 entries of `history`, oldest first.
2. **Find what Jake cleared since the last run.** A previous item counts as cleared when its previous action was actionable (anything except FYI, Waiting on others and Waiting on reviewers) and either:
   - it is no longer open (closed, merged, or gone from the searches), or
   - it is still open but its new action is FYI, Waiting on others or Waiting on reviewers (Jake made his move).
3. Add each cleared item to `cleared` as `{ "src": "jira" | "github", "id", "title", "tier": <its previous tier>, "at": <stamp> }`. Skip an `id` already in today's `cleared`.
4. Only score a source that refreshed in this run. If a source failed (step 7), clear nothing from it: its items did not go away, the fetch did. If both failed, still roll over (sub-step 1) and write the score block.

Done when the score block is rolled over to the day and holds every item cleared since the last run.

### 6. Write the document

`ArtifactData` `set` on collection `radar`, doc_id `current`, with `if_version` set to the version from step 1 (omit it only when the document was missing), and `data` in this shape:

```json
{
  "updatedAt": "<stamp>",
  "stampLabel": "<stamp label>",
  "banner": null,
  "jira":   { "ok": true, "error": null, "items": [ITEM, ...], "closed": [CLOSED, ...] },
  "github": { "ok": true, "error": null, "items": [ITEM, ...], "closed": [CLOSED, ...] },
  "score":  { "date": "<day>", "cleared": [CLEARED, ...], "history": [{ "date": "YYYY-MM-DD", "pts": 12 }, ...] }
}
```

`ITEM`:

```json
{
  "id": "ABC-123 or owner/repo#42",
  "url": "https://…",
  "title": "…",
  "action": "Do the work",
  "tier": "high | medium | low",
  "reason": "One sentence on why it is here and why this tier.",
  "isNew": true,
  "createdAt": "ISO 8601",
  "waitingSince": "ISO 8601: when the next move became Jake's (the asking comment, the review request, the failing check); for Waiting and FYI items, the last activity",
  "lastWho": "Display name or login of whoever acted last; \"you\" for Jake",
  "lastAt": "ISO 8601 of that action",
  "priority": "Jira items only: the ticket's priority name, such as Highest, High, Medium, Low or Lowest; null if it has none",
  "tickets": ["GitHub items only: the ticket keys from step 3, such as ABC-123; [] if none"]
}
```

`CLOSED`: `{ "id", "url", "title", "final" }`, where `final` is the final status, or `merged` or `closed`.

`CLEARED`: `{ "src", "id", "title", "tier", "at" }`, from step 5.

- `isNew` is true only when the `id` is missing from the previous set.
- A PR left without view data by a rate limit (step 3) still gets its `tickets` rebuilt: the `<ticket_key_prefix>-<digits>` keys in its current title. Never write a previous `tickets` list as it was.
- Keep every field above even where the page does not show it: the page groups Jira items by `action` and sorts them by `priority`, and it links each PR to the tickets in `tickets`. Jake's own ticket (Do the work) leads and its PRs fold under it; otherwise the PR leads and its ticket folds under it.
- Every timestamp is ISO 8601 with a time zone. The page works out ages from them, so write no relative times.
- Every open item fetched appears exactly once, under its source.
- If the write fails because the version changed, `get` the document again, take its new version, and write once more.

Done when the `set` succeeds.

### 7. Failures

- **One source failed** (an error, a rate limit, or a tool that won't load): copy that source's block from the previous document, set its `ok` to `false` and its `error` to `"Failed at <stamp label>: <short error>. Showing the previous run."`, and set `banner` to the same text with the source's name in front.
- **Both failed**: copy both blocks from the previous document, keep its `updatedAt` and `stampLabel` (they say when the data was fetched), and set `banner` to `"Refresh failed at <stamp label>: <short errors>. Showing the previous run."`.
- **No previous document**: the failed source gets `"items": []`, `"closed": []`, `ok: false` and its error.

## Report

Your final message is one line and nothing else:

`Radar updated <stamp label>: <n> high, <n> medium, <n> low, <n> new, <n> pts today<; failures if any>`
