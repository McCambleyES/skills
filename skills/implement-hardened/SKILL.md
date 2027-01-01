---
name: implement-hardened
description: "Implement a piece of work based on a spec or set of tickets, then review it in capped rounds."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Before changing anything, record the current commit as the **start point** (`git rev-parse HEAD`).

While you work:

- Make the smallest change that fully solves the problem. Fix the root cause, even if that takes a larger diff.
- Don't refactor, rename or reformat unrelated code. Mention it instead.
- Look for existing helpers and patterns before writing new ones.
- Don't add abstractions, options or fallbacks the task doesn't need.
- Extend existing tests where they fit. Add a new test for any new behavior or bug fix that isn't covered. Never weaken a test to pass.
- Before finishing, review the diff and remove anything unnecessary.

Call the Skill tool with "tdd" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, commit your work to the current branch.

## Review rounds

Run at most two rounds. Round 1 covers the start point to `HEAD`. Round 2 covers only round 1's fix commits, and runs only if round 1 fixed something.

Each round:

1. Call the Skill tool with "code-review", passing the round's fixed point and the ticket key or spec path, so it has both without asking.
2. Spawn a fresh-context sub-agent to hunt bugs in `git diff <fixed point>...HEAD`: logic errors, unhandled edge cases and error paths, null handling, off-by-one errors, races, and callers the change breaks. Each finding names a concrete input or state that fails. Under 400 words.
3. Verify each finding against the code before acting on it. A finding is **blocking** when it is a confirmed bug, a hard breach of a documented standard, or a requirement that is missing, partial or wrong. Fix every blocking finding, rerun the affected tests, and commit the fixes on top. Smells and other judgement calls go in the report. Fix one only when the fix is small and plainly better.

A round is done when every finding is fixed, skipped with a reason, or left open.

## Report

End with the review findings in three groups: fixed, skipped (with the reason), and still open after round 2. If the repo's agent rules require a second human reviewer for an area the change touches, such as payment code, say so.
