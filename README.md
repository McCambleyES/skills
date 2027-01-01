# Skills

Claude Code skills I use day to day. Each folder under `skills/` is one skill.

| Skill | What it does |
|---|---|
| [`build-board`](skills/build-board/SKILL.md) | Turn a development plan into a live, shared build board on claude.ai. |
| [`explain-with-slides`](skills/explain-with-slides/SKILL.md) | Build a claude.ai slide deck that explains a topic in plain language, in Vector or Minimal. |
| [`explainer-video`](skills/explainer-video/SKILL.md) | Turn an explanatory document into a silent, animated explainer video (MP4). |
| [`go-crazy`](skills/go-crazy/SKILL.md) | Work one person's tasks on a build board with parallel subagents, rechecking on a timer. |
| [`human-code-review`](skills/human-code-review/SKILL.md) | Review a colleague's pull request with you deciding every finding, and get paste-ready comments to post yourself. Each finding shows how severe it is, how likely it is to happen, and a short reason for both. Those ratings are for you and are never posted. It runs the PR's tests locally, reproduces findings where it can, reads the repos and libraries the change depends on, and checks whether the change undoes an earlier bug fix. The review opens with your decision and what the author should do next, then lists only the gaps. Test counts and met acceptance criteria stay in your local review file. On risky tiers you define, such as payments, an extra agent hunts for that tier's failures. Comments are plain by default, or labelled if you choose. It suggests an order to read the changed files, following the ticket's main flow and leaving tests aside. Add `--learn` for a short primer on the ticket and the code it touches, or `--go` for a faster pass that skips your first read and shows only `[blocking]` and `[should fix]` findings. |
| [`implement-hardened`](skills/implement-hardened/SKILL.md) | Implement a piece of work from a spec or tickets test-first, then review it in up to two rounds. Each round runs a standards and spec review plus a bug hunt, fixes the blocking findings and commits them. It ends with a report of what it fixed, skipped and left open. |
| [`iso-plain-language`](skills/iso-plain-language/SKILL.md) | Write polished prose for people in plain language that follows ISO 24495-1:2023. |
| [`minimal`](skills/minimal/SKILL.md) | Minimal, a flat, square, greyscale design system with black ink on white paper, 1px rules and colour only for meaning. Includes a kit for flows, journey maps and boards. |
| [`neobrutalism`](skills/neobrutalism/SKILL.md) | Neobrutalism, a loud flat design system after neobrutalism.dev, with 2px black borders, hard offset shadows, one bright main colour on a tint of itself, bold DM Sans, 17 colour palettes and decorative stars. |
| [`pebble`](skills/pebble/SKILL.md) | Pebble (also called Heroesque), a soft light-first design system after HeroUI, with borderless shadow-lifted surfaces, large radii, pill buttons that press in and tinted status colours. |
| [`project-status-ticker`](skills/project-status-ticker/SKILL.md) | Report where a project stands and what to do next, from an epic, a build board, a plan or a set of links: a plain-language paragraph anyone can read, then short rows for the person driving the build. Built to run on a loop. |
| [`radar`](skills/radar/SKILL.md) | Refresh a claude.ai page that lists the Jira tickets assigned to you, the GitHub pull requests that are yours or need your review, and questions waiting for your answer. It sorts them by what to do next. It has filters (including one by repo) and a short summary of each teammate's work. Runs once or on a timer. |
| [`shadcn-ui`](skills/shadcn-ui/SKILL.md) | shadcn/ui as a design system in plain CSS, with neutral tokens, 1px borders, faint shadows, Geist type and Lucide icons. |
| [`ski-patrol`](skills/ski-patrol/SKILL.md) | Find the pull requests under a Jira ticket or epic where reviewers asked for changes, then work each comment with you. Each pull request opens with a one-paragraph refresher on the work it does. Then you get a sign-off when the fix needs no decision, a short grill when it does. It pushes the fixes, and posts replies and updates GitHub and Jira only when you say yes. It warns you when a run is too big for one session, and gives you one command per pull request instead. Add `--must-fix` to skip comments that can wait, or `--crew` to send one subagent per pull request while you make the decisions in the main session. |
| [`update-skills-repo`](skills/update-skills-repo/SKILL.md) | Publish your own skills to a public GitHub skills repo, with proprietary information removed and this README kept current. Add `--third-party` to update skills you installed from other people's repos without losing your own edits to them. |
| [`vector`](skills/vector/SKILL.md) | Vector (also called Linearesque), a quiet dark-first design system with lit gradient borders, faint glows and two-tone icons. |

## Install

Install into `~/.claude/skills/`. Some skills refer to each other by that path (for example, `go-crazy` reads `~/.claude/skills/build-board/`).

With the [skills CLI](https://github.com/vercel-labs/skills), which lets you pick skills and install them globally:

```sh
npx skills add McCambleyES/skills
```

Or clone and link them by hand:

```sh
git clone https://github.com/McCambleyES/skills.git ~/src/skills
for s in ~/src/skills/skills/*/; do ln -s "$s" ~/.claude/skills/; done
```

Run `git pull` in the clone to update.

## Before you use them

- **claude.ai account.** `build-board`, `go-crazy`, `project-status-ticker`, `explain-with-slides` and `radar` create or read claude.ai artifacts, so Claude Code must be signed in with a claude.ai account that has artifacts enabled.
- **`vector` is the design system behind three skills.** `build-board`, `explain-with-slides` and `explainer-video` carry their own copies of its tokens, so they work without it. Install it to style other work in Vector, or to change Vector: its `SKILL.md` says how to pass a change on to the other three.
- **`explain-with-slides` also carries Minimal's colours**, so it makes Minimal decks without the `minimal` skill installed.
- **Changing a design system needs Python 3.** `vector`, `minimal`, `neobrutalism`, `pebble` and `shadcn-ui` build their `tokens.css` from `tokens.json` with a Python script. Using them as they are needs nothing.
- **`explainer-video` setup.** Needs Node and Chrome. Run `bash ~/.claude/skills/explainer-video/scripts/setup.sh` once.
- **`minimal` and `neobrutalism` each have a claude.ai copy only their author can open.** Each `SKILL.md` asks you to keep a Design System artifact in step with the files. Skip that step, or point it at your own copy.
- **Build boards.** Each person whose agent writes to a board needs Contributor or Editor access to that board's artifact.
- **`go-crazy`, `project-status-ticker`, `human-code-review`, `radar` and `ski-patrol`** run only when you type `/go-crazy`, `/project-status-ticker`, `/human-code-review`, `/radar` or `/ski-patrol`. Claude won't start them on its own. `project-status-ticker` can also run from a `/loop` prompt that names it.
- **`iso-plain-language` is used by other skills.** `explain-with-slides`, `explainer-video`, `project-status-ticker` and `update-skills-repo` load it, so install it with them.
- **`implement-hardened` setup.** It needs Matt Pocock's `tdd` and `code-review` skills (`npx skills add mattpocock/skills`). It runs only when you type `/implement-hardened` with a ticket or spec. It commits to the branch you're on, so start it on your feature branch.
- **`human-code-review` setup.** It needs the `gh` CLI signed in, and Matt Pocock's `code-review` skill (`npx skills add mattpocock/skills`), which it calls for the standards and spec checks. It runs tests and type-checks only on your machine, so each repo it reviews needs its local setup. Without that setup, it says what it couldn't run. Write your team's facts to `~/.claude/code-review-profile.md`: where your team docs live, your ticket key format, your risk tiers and which one gets the light review, a risk brief for each tier that needs extra scrutiny, your release branches, your known-issues and glossary pages, and any test caveats. Without that file, the skill asks for each fact when it needs it. It saves each review to `~/.claude/pr-reviews/`. With `--learn`, it builds its primer from your team docs, so name your glossary and architecture pages in the profile.
- **`radar` setup.** It needs the `gh` CLI signed in and the Atlassian plugin for Claude Code, whose Jira tools it uses. To repeat on a timer, it also needs the `loop` skill. Then:
  1. Write `~/.claude/radar-config.md` with one `key: value` line for each of these keys: `radar_page_url`, `radar_page_slug`, `jira_cloud_id`, `jira_browse_url` (for example `https://your-site.atlassian.net/browse/`), `ticket_key_prefix`, `github_login`, `name_search` (your surname) and `code_review_rule` (where your team's review rule is written), `approvals_needed` (approvals a pull request needs to merge), `approvals_enough` (approvals after which a pull request without a money or payment label no longer needs your review, while someone else is still asked) and `my_areas` (the repos and products you own or work in most). For the Team section, also add one `team_<slug>: Display name | Jira accountId | GitHub login` line per person, plus `github_org` (the GitHub organization to search for their pull requests), `team_lookback_days` and `team_ticket_days`. `radar/REFRESH.md` says what each one is for.
  2. Publish your own Radar page: run `python3 ~/.claude/skills/radar/scripts/wrap.py <file>.html` and publish that file as a claude.ai artifact with a database. Then put its link and slug in the config.

  The page offers five design systems. Changing them needs Python 3 and the `minimal`, `pebble`, `shadcn-ui`, `vector` and `neobrutalism` skills installed beside `radar`.
- **`ski-patrol` setup.** It needs the `gh` CLI signed in, the Atlassian plugin for Claude Code for its Jira tools, and Matt Pocock's `tdd` skill (`npx skills add mattpocock/skills`) for fixes that change behaviour. Write your team's facts to `~/.claude/ski-patrol-profile.md`: your GitHub org and where your clones live, your ticket key format and Jira site, the status names for "changes requested" and "in review", your commit format, which bots to treat as advisory, your money-path rules and any test caveats. Without that file, the skill asks for each fact when it needs it. It only finds pull requests you opened whose titles start with `[<ticket key>]`. To answer a reviewer's question or settle a decision, it opens the specs, prototypes and designs linked from the ticket and its parent epic. Claude Code needs access to wherever those live, such as claude.ai artifacts or the Figma connector. If a link won't open, it asks you rather than guessing. `--crew` needs Claude Code's subagent tools (`Agent` and `SendMessage`) and runs up to 5 subagents at once, so it uses more of your plan than a single run. Add the local copy of your team docs to the profile, so it reads them from disk.
- **`project-status-ticker` setup.** It reads Jira through the Atlassian plugin for Claude Code, GitHub through the `gh` CLI, signed in, and build boards and plans through claude.ai artifacts. It looks for local clones in folders named after each repo, one level under the folder you start Claude Code in. To repeat it on a timer, use the `loop` skill, for example `/loop 15m /project-status-ticker <epic key>`. It only reads: it fetches each local clone and keeps its last snapshot in the session's scratch folder.
- **`update-skills-repo` publishes to your own account.** It needs the `gh` CLI signed in and Python 3. It keeps its clone at `~/dev/skills` and pushes to `github.com/<your account>/skills`, creating that public repo on the first run. It never publishes skills you installed from other people's repos. With `--third-party`, it updates those skills instead, so it also needs Node for the skills CLI. It backs them up to `~/.claude/backups/`, shows you what would change, and installs only after you say yes. To keep one of your own skills private, put an empty file named `.private` in its folder.
