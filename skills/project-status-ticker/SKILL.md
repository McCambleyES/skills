---
name: project-status-ticker
description: "Report where a project stands and what to do next, from an epic, a plan or a set of links. Built to run on a loop. Invoke only when the user names /project-status-ticker or from a /loop prompt; never on your own initiative."
argument-hint: "<Jira epic or tickets, plan artifacts, note paths, PR or repo links>"
---

# Project status ticker

One status check per run: where the project stands, the one action to take next, who owes what, and what changed since the last check. It is built to tick on a loop, for example `/loop 15m /project-status-ticker LIB-10 https://claude.ai/artifact/…`.

`$ARGUMENTS` is any mix of sources: a Jira epic (it stands for its child tickets), Jira tickets, claude.ai artifacts or docs, Markdown note paths, GitHub pull requests or repos.

**Read-only.** Every action is a read. The only writes are `git fetch` and this skill's own state file. Tickets, branches, pull requests, checkouts and files stay exactly as found. When something looks wrong, report it under **Attention**; acting on it is the user's call.

## 1. Load the last snapshot

The state file is `project-status-ticker/<slug>.json` in the session's scratchpad directory (`$TMPDIR` when there is none). `<slug>` is a short, stable name derived from `$ARGUMENTS`, so the same inputs always reach the same file. It holds the previous check's snapshot and its time. No file means this is the first check.

Done when you hold the previous snapshot, or know there is none.

## 2. Gather in a subagent

A loop running all day would fill this session with tracker and GitHub output, so the gathering happens in a fresh subagent and only its snapshot comes back. Dispatch one (general-purpose, foreground) with `$ARGUMENTS`, the read-only rule above, the gathering list below and the snapshot schema, and ask for the snapshot as its only reply.

Gathering, redone in full on every check so new tickets and new links are picked up:

- **Sources.** Expand an epic to its children (JQL `parent = <key>`). Read claude.ai links with the Artifact tool, or the docs tools for a Claude doc, never a web fetch. Read note paths from disk and GitHub links with `gh`. Follow links inside these sources one hop to reach the plan, the tickets and any per-ticket prompts.
- **Order.** An order the plan states wins. Without one, use the tickets' "blocks" links, then the epic's rank order. Record which source the order came from.
- **Tickets.** For each: status, blockers, the repos it names (from its text, its development links or its pull requests), people the ticket or plan says owe something, gates it names (dates, approvals, releases), and where the plan keeps its prompt or instructions, if it has any.
- **Repos.** Find a local clone as a folder with the repo's name under the working directory, one level down. In it: `git fetch`, the checked-out branch, and `git status --porcelain`. Find each ticket's branches and pull requests by its key (`gh pr list --state all --search <key>`): draft or ready, review decision, check results, latest comment time, merged or not, head commit. For a branch stacked on a parent ticket's branch, record whether the parent has commits the child lacks (`git merge-base --is-ancestor origin/<parent> origin/<child>`) and whether the parent merged after the child branched.

Snapshot schema (JSON):

```
{
  "checkedAt": "ISO time",
  "orderFrom": "plan | blocks links | epic rank",
  "tickets": [{
    "key": "...", "title": "...", "status": "...",
    "blockers": ["key"], "promptAt": "where the plan keeps its prompt, or null",
    "waitingOn": [{"who": "...", "what": "..."}],
    "gates": ["..."],
    "repos": {"<repo>": {"branch": "... or null", "parentBehind": false,
      "pr": {"number": 0, "url": "...", "draft": true, "review": "...", "checks": "pass | fail | pending",
             "lastCommentAt": "...", "merged": false, "headSha": "..."} }}
  }],
  "clones": {"<repo>": {"path": "...", "branch": "...", "dirty": false}}
}
```

Done when the subagent has returned a snapshot covering every ticket the sources name.

## 3. Work out the status

Each ticket repo sits at one **stage**: not started → branch pushed → PR draft → PR ready → changes requested → merged. The ticket is done when its tracker status is done.

- **Run done:** a ticket's run is done once it has a pull request in every repo it names.
- **Next:** the first ticket in plan order whose run isn't done and whose blockers each have a pushed branch or a merged pull request. Within a ticket, follow the order the plan gives its repos. Name where the plan keeps that ticket's prompt.
- **Busy:** a clone with a ticket branch checked out and uncommitted changes has a run in progress. Leave that repo out of **Next**; pick work in another repo, or say to wait.
- **Attention:** changes requested, a review comment newer than the last snapshot, failing checks, or a parent branch that gained commits or merged after its child branched (say to bring the child up to date, naming the plan's sync prompt if it has one). Add a gate the tickets name that is due within two days.
- **Changed:** every difference between this snapshot and the previous one: stage moves, new pull requests, reviews, merges, status changes, new tickets.

## 4. Report

At most 8 short lines, ticket keys with a short title, in plain words. Put each section on its own line with an empty line between sections, so the sections don't run together:

```
**Now:** LIB-14 (loan limits) has a draft PR in api; its web run is in progress.

**Next:** LIB-15 (renewals), api run. Prompt: "Renewals" in the plan.

**Waiting on:** Ana to review LIB-12's PR; the migration in LIB-12 for the DBA.

**Attention:** LIB-12 got review fixes after LIB-14 branched; bring LIB-14 up to date.

**Changed:** LIB-14's api PR opened; LIB-12 moved to changes requested.
```

Leave out **Attention** when nothing needs action. On the first check, **Changed** reads "First check." When nothing changed since the previous check, the whole report is one line:

`No change since <HH:MM>. Next: <action>.`

## 5. Save the snapshot

Write this check's snapshot and time to the state file, replacing the previous one.

Done when the state file holds this check's snapshot.
