# Radar refresh

You rebuild the data behind Jake's Radar page, a claude.ai artifact that lists the open Jira tickets assigned to him, any other open ticket where someone is waiting for his answer, and the open GitHub pull requests (PRs) that are his or need his review or reply, sorted so he can see what to do next. You are **read-only** everywhere except one document in the page's database: search, view and list only. Your one write is that document.

## Constants

Read `~/.claude/radar-config.md` first. It holds Jake's private settings as `key: value` lines, and the steps below use them by key in angle brackets:

| Key | What it is |
|---|---|
| `radar_page_url` | The Radar page |
| `radar_page_slug` | The page's slug, for the `db_get` and `db_write` tools |
| `jira_cloud_id` | The Jira site's cloudId |
| `jira_browse_url` | Prefix of a Jira ticket URL; add the key |
| `ticket_key_prefix` | The Jira project key in ticket keys, such as `ABC` in `ABC-123` |
| `github_login` | Jake's GitHub login (searches use `@me`) |
| `name_search` | Jake's surname, for the Jira text search |
| `code_review_rule` | Where the team's Code Review rule is written |
| `approvals_needed` | How many approvals a PR needs before it merges |
| `approvals_enough` | How many approvals make a PR without a money or payment label reviewed enough, while another reviewer is still asked |
| `my_areas` | The repos and products Jake owns or works in most |
| `team_<slug>` | One per person on the Team section, in page order: `Display name \| Jira accountId \| GitHub login` |
| `github_org` | The GitHub organization the team summaries search for each person's PRs |
| `team_lookback_days` | How many days of merged PRs the team summaries cover |
| `team_ticket_days` | The team summaries cover only tickets updated in this many days |

The Radar document is collection `radar`, doc_id `current`. If the config is missing, stop and report that as the one line.

Load deferred tools with one ToolSearch: `select:ArtifactData,mcp__plugin_atlassian_atlassian__atlassianUserInfo,mcp__plugin_atlassian_atlassian__searchJiraIssuesUsingJql,mcp__plugin_atlassian_atlassian__getJiraIssue,mcp__plugin_atlassian_atlassian__listJiraIssueComments`. Use only the `mcp__plugin_atlassian_atlassian__` Jira tools.

Some sessions have no `ArtifactData`. Then load `mcp__claude-artifacts__db_get` and `mcp__claude-artifacts__db_write` instead, with `radar_page_slug` from the config as the slug. Wherever a step says `ArtifactData` `get`, use `db_get` on path `radar/current`. Where it says `set` with `if_version`, use `db_write` with one `set` op on that path and `ifVersion`.

Run `gh` commands strictly one at a time: wait for each to return before starting the next, and never put two `gh` calls in the same message. GitHub's secondary rate limit rejects bursts of simultaneous requests with HTTP 403, even when the hourly quota is nearly full. Shape output with each command's `--json` and `--jq` flags. Pipes, `&&` and `gh api` fall outside the permission allowlist and stall the run on a prompt.

## Fresh data every run

Build every item from what you fetched in this run. The previous document tells you only these things: which ids are new (`isNew`), each item's previous `action` and `flags` (for step 3's partial-refresh rule), the blocks to fall back on when a source fails (step 7), and each team member's previous summary and `inputs` (step 5). Never copy an item, or any of its fields, from it into the new document, even when the item looks unchanged:

- **Jira:** write every field of every open ticket (title, priority, `waitingSince`, `lastAt`, `createdAt`, action, tier and reason) from this run's search results and comments.
- **GitHub:** write every PR's search fields (title, `createdAt` and URL) from this run's search, and run `gh pr view` for every open PR, including those whose `updatedAt` has not changed. Skipping a PR because it looks unchanged is not allowed.
- **The one exception:** when a GitHub call fails with HTTP 403 or 429, follow step 3's partial-refresh rules for the PRs it left without view data. That is the only time a PR's action, reason or flags may come from the previous document.

## Steps

### 1. Clock and previous run

- Run `date -u '+%Y-%m-%dT%H:%M:%SZ'` (the **stamp**), `date '+%Y-%m-%d %H:%M %Z'` (the **stamp label**) and `date '+%Y-%m-%d'` (the **day**, Jake's local date).
- `ArtifactData` `get` the Radar document. Keep its `version` for the write in step 6. Collect every item `id` in `jira.items` and `github.items` as the **previous set**, keeping each previous item's `action` and `flags`. Keep each source block for the failure fallback in step 7, and keep its `team` block for step 5. A missing document means an empty previous set and no version. Ignore any `score` block or `closed` lists in it: the page no longer uses them, and step 6 leaves them out.

Done when you have the stamp, stamp label, day, previous set and version (or know the document is missing).

### 2. Jira

Call `atlassianUserInfo` for Jake's accountId. Then run one search with `searchJiraIssuesUsingJql`, paging with `nextPageToken` until `isLast` is true:

- **Open:** `(assignee = currentUser() OR reporter = currentUser() OR watcher = currentUser() OR text ~ "<name_search>") AND statusCategory != Done ORDER BY updated DESC`, with `fields`: `["summary","status","priority","duedate","labels","assignee","issuetype","created","updated","comment"]` and `maxResults: 100`. The search is wide only to find questions. A ticket not assigned to Jake stays on Radar only while it holds an open question to him (below); being its reporter, a watcher, a Jira reviewer or named in the text is never enough. Jake chose this on 2027-01-01.

For each open ticket, keep its priority name (`priority.name`, such as Highest or Medium), and read its last three comments: who wrote each, when, and whether they hold an **open question to Jake**. That means a comment by someone else, which asks him something by name or mention, or asks something in answer to his own comment, and which he hasn't answered with a later comment. A later comment by a third person or a bot doesn't close it, unless it answers the question. Then drop every ticket that is neither assigned to Jake nor holds an open question to him.

Done when every open ticket has its comment reading, the unassigned tickets without an open question are dropped, and the search reached `isLast`.

### 3. GitHub

Two searches, each `--limit 100`, run in this order, one after another:

- `gh search prs --involves=@me --state=open --json number,title,url,repository,author,isDraft,createdAt,updatedAt,labels`
- `gh search prs --review-requested=@me --state=open --json number,url,repository`

Then, for every open PR, changed or not, one at a time: `gh pr view <url> --json author,headRefName,reviewDecision,reviewRequests,latestReviews,statusCheckRollup,mergeable,comments,labels,additions,deletions,changedFiles,commits --jq '{lastCommitAt: .commits[-1].committedDate} + del(.commits)'`. The `--jq` keeps only the newest commit's time (`lastCommitAt`), which step 4 needs for Re-review, instead of every commit.

Collect each PR's **tickets**: every distinct `<ticket_key_prefix>-<digits>` key, case ignored and written in capitals, found in its title or its branch name (`headRefName`), title first. Leave out keys that appear only in the description (`body`): descriptions list related and released tickets, and the page would fold every one of them. The page uses these keys to fold a ticket and its PR into one entry. Work out `tickets` afresh on every run and never copy them from the previous document. For a PR without view data this run, for whatever reason, take keys from its title alone.

If a `gh` call returns HTTP 403 or 429, make no more `gh` calls this run, and keep whatever already succeeded:

- **The open search failed:** GitHub fails as a whole (step 7).
- **Only the review-requested search or some `pr view` calls failed:** carry on with what you fetched. For a PR missing its view data, classify it from its search fields, reuse its action and flags from the previous document if it is there, and end its reason with "Details not refreshed." Set `github.ok` to `true` and `github.error` to `"Partly refreshed at <stamp label>: <what failed> (<short error>)."`. The page shows that as a quiet note, with no failure banner.

Done when every open PR has its view data and its tickets, or the failure is handled as above.

### 4. Classify each open item

Give each item one **action**, one **tier** and its **flags**. The first matching action wins. The page shows the action as the card's one action pill and the flags as up to two reason pills, and shows the reason only on hover, so keep the reason to one short sentence.

**Reviewed enough: check this first.** Never offer Jake a review that the PR no longer needs. A PR that asks Jake to review (Review requested or Re-review below) is **reviewed enough** when no reviewer's latest review is `CHANGES_REQUESTED` and either:

- it has `<approvals_needed>` approvals, counting each reviewer in `latestReviews` whose state is `APPROVED`, or
- it has `<approvals_enough>` or more, carries no label containing `money` or `payment`, and someone other than Jake is still in `reviewRequests`. A PR needs `<approvals_needed>` approvals to merge, so when Jake is the only reviewer still asked, his review is still needed.

Keep a reviewed-enough PR as Review requested or Re-review only when you judge that Jake should still look. Start its reason with "Reviewed enough (<n> approvals). Kept: <why>." Grounds for keeping it:

- It is in `<my_areas>`.
- It is on the payment path and is large (as a guide, over 400 changed lines) or changes the core of card, gateway or refund handling.
- A comment asks Jake by name for his review.
- Jake reviewed it before and the author asked him again.

A reviewed-enough PR that you do not keep stays on the list, so Jake never loses sight of it. Ignore the review request and classify the PR by the other GitHub actions, which makes it FYI unless another action fits; the page keeps FYI items in its folded "Nothing needed from you" section. Start its reason with "Reviewed enough (<n> approvals); no review needed from you."

**Review asks come only from GitHub.** Jake has a review to do only when a PR asks him (he is in its `reviewRequests`, or it matched the review-requested search). Ignore the Jira Reviewers field entirely, and never mention it in a reason.

**Jira actions**
1. **Reply**: the ticket holds an open question to Jake (step 2). This is the only action a ticket not assigned to him can have. Its reason says who asked and what, and its `waitingSince` is that comment's time.
2. **Waiting on others**: the status is Code Review and Jake's open PR carrying the ticket's key has the action Waiting on reviewers, or Jake wrote the newest comment asking someone else for something the ticket can't move without.
3. **Do the work**: everything else. For a ticket in Code Review with no open PR of Jake's, his move is to move the ticket on.

Classify the PRs first, because action 2 reads their actions. Code Review follows the team's rule (`<code_review_rule>`).

**GitHub actions**
1. **Re-review**: Jake is not the author, he has a review in `latestReviews`, and either he is in `reviewRequests` again (asked back), or his latest review is `CHANGES_REQUESTED` or `COMMENTED` and `lastCommitAt` is later than its `submittedAt` (the author pushed after his comments). New commits after an approval alone do not ask him back.
2. **Review requested**: Jake is in `reviewRequests`, or matched the review-requested search.
3. **Fix your PR**: Jake is the author and any of these is true: `reviewDecision` is `CHANGES_REQUESTED`, a check in `statusCheckRollup` failed, or `mergeable` is `CONFLICTING`.
4. **Reply** (check this **before** actions 1 and 2 when the PR is someone else's and is a draft or has changes requested, because the page sets those reviews apart and the question would be lost): a comment or review holds an open question to Jake (as step 2 defines it, with `@<github_login>` as his mention). Its reason says who asked and what, and its `waitingSince` is that comment's time. When an earlier action wins and there is also an open question, say so in that action's reason.
5. **Waiting on reviewers**: Jake is the author, with no blocker above.
6. **FYI**: a PR that asks Jake to review but is reviewed enough and not kept.
7. **Leave out**: everything else. A PR with no open question to him, where he was only mentioned, commented or approved before, with no move for him now, does not go in the document.

**Last reviewer.** Set `lastReviewer` to `true` on a Review requested or Re-review PR when Jake is the only person left in `reviewRequests` and the PR has fewer than `<approvals_needed>` approvals: nobody else can unblock it. The page shows a "Final reviewer" pill beside its action pill. Every other item gets `false`.

**Flags** (GitHub items; Jira items get `[]`). List every one that is true, in this order. The page shows at most two, and adds Stale itself from `lastAt` (no activity for 7 days), so never write Stale:
- `"Changes requested"`: `reviewDecision` is `CHANGES_REQUESTED`.
- `"CI failing"`: a check in `statusCheckRollup` failed.
- `"Conflict"`: `mergeable` is `CONFLICTING`.
- `"Draft"`: `isDraft` is true.

Flags are facts about the PR, so write them whatever the action is.

**Tiers**
An action of FYI, Waiting on others or Waiting on reviewers is always **low**, whatever its label, priority or due date, and is never moved up. For every other action:

- **high**: any of these.
  - A Jira priority of Highest or Blocker.
  - Due today, overdue, or due within 2 days.
  - A label containing `money` or `payment`.
  - An action of Reply, Review requested or Re-review that has been waiting over 2 days.
  - An action of Fix your PR.
- **low**: no activity for over 14 days.
- **medium**: everything else.

You may move any other item one tier, saying why in its reason ("Bumped: release blocker per comment"). Ground every reason in what the item says.

Done when every open item has an action (or is left out under GitHub action 7), a tier, `lastReviewer`, its flags and a one-line reason drawn from its data.

### 5. Team summaries

The page's Team section gives each person in the `team_<slug>` config lines a short plain-language summary of what they are working on. It is read-only like the rest of the run, and it is separate from Jake's own items and never changes them.

**Gather, for every person.** Work out the **since** date: the day minus `<team_lookback_days>` days (`date -v-<n>d '+%Y-%m-%d'`).

- **Jira:** one search for everyone, paging to `isLast`: `assignee in (<every accountId>) AND (statusCategory != Done OR updated >= -<team_ticket_days>d) ORDER BY updated DESC`, fields `["summary","status","assignee","priority","updated"]`, `maxResults: 100`. Fetch every page: a skipped one leaves people's summaries and `inputs` incomplete. Split the results by assignee. This takes every open ticket, whatever its status (To Do, In Progress, Code Review, QA), plus tickets finished in the last `<team_ticket_days>` days.
- **GitHub:** two searches per person, one at a time like every `gh` call:
  - `gh search prs --owner <github_org> --author <login> --state open --limit 30 --json number,title,url,repository,isDraft,updatedAt`
  - `gh search prs --owner <github_org> --author <login> --merged-at ">=<since>" --limit 30 --json number,title,url,repository,closedAt`

  If a `gh` call returns HTTP 403 or 429, stop GitHub calls as step 3 says and treat every person not yet fetched as failed below.

For each person build **inputs**: a sorted list of strings, one per ticket (`ABC-123:<status name>`) and one per PR (`owner/repo#42:open`, `:draft` or `:merged`).

**Write only what changed.** Find the person in the previous `team.people` by `name`. If their previous `inputs` equal this run's exactly, copy their previous `summary` and `writtenAt` unchanged. Otherwise write a new summary and set `writtenAt` to the stamp. This is the one place the previous document's text may be reused, because the work behind it has not changed.

**How to write a summary.** 3 to 5 sentences, about 60 to 110 words, in plain language for a manager who knows the products but not the code:

- Lead with the main thread of work: what it is for, in product terms (the POS, CNS, eStore, API, scanners), not file or function names. Group related tickets and PRs into one thread instead of listing them.
- Then say where it stands: in progress, in code review, in QA, merged this week. Then mention any smaller items in one sentence.
- Name ticket keys only for the one or two main threads, in brackets, such as (ABC-812).
- Describe the work, never judge the person. No "behind", "slow", "only", "busy", no comparisons between people, and no guesses about effort or hours.
- Use only what the tickets and PRs say. If a person has no open tickets, no recently finished tickets and no open or merged PRs, write "Nothing open in Jira or GitHub." and nothing else.
- Write about Jake in the third person like everyone else.

**Shape.** Each person is:

```json
{
  "name": "Display name",
  "summary": "3 to 5 sentences.",
  "writtenAt": "ISO 8601: when this summary was written",
  "inputs": ["ABC-123:In Progress", "owner/repo#42:open"],
  "error": null
}
```

The page shows the summary alone, so write no ticket or PR lists, and drop any that the previous document holds.

**Failures.** If the Jira search fails, or a person's GitHub searches fail, keep that person's previous entry as it was (or write `"summary": null` if there is none) and set their `error` to `"Not refreshed at <stamp label>: <short error>."`. A team failure never sets the page `banner` and never fails Jira or GitHub.

Done when every person in the config has an entry, in config order.

### 6. Write the document

`ArtifactData` `set` on collection `radar`, doc_id `current`, with `if_version` set to the version from step 1 (omit it only when the document was missing), and `data` in this shape. Write only these keys: a `score` block or `closed` list left from an older run is dropped by this write.

```json
{
  "updatedAt": "<stamp>",
  "stampLabel": "<stamp label>",
  "banner": null,
  "jira":   { "ok": true, "error": null, "items": [ITEM, ...] },
  "github": { "ok": true, "error": null, "items": [ITEM, ...] },
  "team":   { "updatedAt": "<stamp>", "lookbackDays": <team_lookback_days>, "ticketDays": <team_ticket_days>, "people": [PERSON, ...] }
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
  "reason": "One short sentence on why it is here and why this tier; the page shows it on hover over the action pill.",
  "isNew": true,
  "createdAt": "ISO 8601",
  "waitingSince": "ISO 8601: when the next move became Jake's (the asking comment, the review request, the failing check); `gh pr view` doesn't say when a review was requested, so use the PR's `createdAt` for Review requested; for Waiting and FYI items, the last activity",
  "lastAt": "ISO 8601 of the last activity by anyone (a commit, review, comment or status change); the page shows Stale after 7 days without one",
  "lastReviewer": false,
  "flags": ["GitHub items only, from step 4: Changes requested, CI failing, Conflict, Draft; [] if none. Jira items: []"],
  "priority": "Jira items only: the ticket's priority name, such as Highest, High, Medium, Low or Lowest; null if it has none",
  "tickets": ["GitHub items only: the ticket keys from step 3, such as ABC-123; [] if none"]
}
```

`PERSON`: the shape in step 5.

- `isNew` is true only when the `id` is missing from the previous set.
- A PR left without view data by a rate limit (step 3) still gets its `tickets` rebuilt: the `<ticket_key_prefix>-<digits>` keys in its current title. Never write a previous `tickets` list as it was.
- Keep every field above even where the page does not show it: the page groups Jira items by `action` and sorts them by `priority`, and it folds tickets and PRs together by `tickets`. Jake's own ticket (Do the work) leads and its PRs fold under it; otherwise the PR leads and its ticket folds under it.
- Every timestamp is ISO 8601 with a time zone. The page works out ages from them, so write no relative times.
- Every open item fetched appears exactly once, under its source, except the unassigned tickets dropped in step 2 and the PRs left out under GitHub action 7.
- If the write fails because the version changed, `get` the document again, take its new version, and write once more.

Done when the `set` succeeds.

### 7. Failures

- **One source failed** (an error, a rate limit, or a tool that won't load): copy that source's block from the previous document (without any `closed` list), set its `ok` to `false` and its `error` to `"Failed at <stamp label>: <short error>. Showing the previous run."`, and set `banner` to the same text with the source's name in front.
- **Both failed**: copy both blocks from the previous document, keep its `updatedAt` and `stampLabel` (they say when the data was fetched), and set `banner` to `"Refresh failed at <stamp label>: <short errors>. Showing the previous run."`.
- **No previous document**: the failed source gets `"items": []`, `ok: false` and its error.

## Report

Your final message is one line and nothing else:

`Radar updated <stamp label>: <n> high, <n> medium, <n> low, <n> new, <n> team summaries rewritten<; failures if any>`
