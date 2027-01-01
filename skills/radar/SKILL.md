---
name: radar
description: Refresh the Radar page on claude.ai (Jira tickets assigned to Jake, GitHub PRs that are his or ask for his review, and questions waiting for his answer, grouped by importance and action). /radar runs once; /radar <interval> repeats; /radar stop ends the repeat.
disable-model-invocation: true
argument-hint: "[interval, e.g. 30m or 1h | stop]"
---

Refresh the Radar page (its link is `radar_page_url` in `~/.claude/radar-config.md`) once, or on a repeating interval. The page renders from its own database, so a refresh writes data only: the page itself is republished only when its design changes (source: `page.html` in this folder). The page draws itself in any of five design systems (Minimal by default, Pebble, shadcn/ui, Vector, Neobrutalism), picked from a dropdown beside the layout and theme toggles, and each browser remembers the choice. Before you change or republish `page.html`, read `PAGE.md` in this folder: it holds how the systems are built in, the rules for restyling one, and the republish steps. Radar lists the Jira tickets assigned to Jake, plus any other ticket or PR where someone asked him a question he hasn't answered. Being reporter, watcher, Jira reviewer or named in the text never adds a ticket on its own. Review asks come only from GitHub. Jake finds too many links overwhelming, so each item has one link, its title; add no others without his asking. The page folds a linked ticket and PR into one entry (Jake's own ticket leads; otherwise the PR leads), groups Jira by action and then Jira priority, offers a repo dropdown in the filter row (a Jira ticket shows under a repo only through a linked PR), and offers a Two columns / One list toggle that each browser remembers. Each card shows one action pill (what Jake does next), a Final reviewer pill when nobody else is still asked to review, and up to two reason pills (Changes requested, CI failing, Conflict, Draft, Stale); every high item that needs Jake shows once, in Do now (five at first, then Show all), the groups below hold the rest, reviews in draft or with changes requested sit apart in "With the author", and items waiting on someone else sit in a folded "Nothing needed from you" section. The High, Medium, Low and New counts follow the filters. A folded Team section gives each person in the config's `team_<slug>` lines a 3 to 5 sentence plain-language summary of their open and recent work, from Jira and GitHub (`REFRESH.md`, step 5); a summary is rewritten only when that person's tickets or PRs change.

Arguments: `$ARGUMENTS`

## First: find the existing loop

Every branch starts here. Load `CronList` and `CronDelete` with ToolSearch (`select:CronList,CronDelete`), call `CronList`, and keep every job whose prompt is `/radar` as the **radar loops**. Loops live only in this session, so a new session has none.

Done when you know the radar loops in this session (often none), with each one's ID, schedule and next run time.

## No argument: one refresh

Dispatch one subagent with the Agent tool:

- `subagent_type`: `general-purpose`
- `model`: `sonnet`
- `description`: `Refresh Radar`
- `prompt`: `Read ~/.claude/skills/radar/REFRESH.md (expand ~ to the home folder) and follow it exactly. Your final message is the single report line it specifies.`

The subagent does all the fetching, so this session holds only its one-line report. When it returns, relay that line to Jake unchanged, followed by the page link. If a radar loop exists, add one line naming its schedule and next run ("Also refreshing every 1h in this session; next at 14:07."). Done when the line is relayed.

## Interval argument: repeat

1. Read the interval as a number and a unit (`m` or `h`). Accept 15m and longer. For anything shorter or unreadable, tell Jake the minimum is 15m and stop: GitHub's search rate limit and Jake's usage both set that floor.
2. Compare with the radar loops:
   - **One loop at this interval already:** keep it, start nothing, and tell Jake it is already running, with its next run time. Stop here.
   - **Any other radar loops:** delete each with `CronDelete`, so exactly one loop remains after step 3. Tell Jake which interval you replaced.
3. Invoke the `loop` skill with args `<interval> /radar`. Each firing then runs the no-argument branch above.
4. Tell Jake the interval, the next run time, the page link, and that the loop ends when he runs `/radar stop` or closes the session (or after 30 days).

## `stop`: end the repeat

Delete every radar loop with `CronDelete` and tell Jake how many you ended. With none, say there was no Radar loop in this session.
