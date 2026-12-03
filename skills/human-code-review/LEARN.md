# Learn mode

Read this when the arguments carry `--learn` or `--eli5`. It adds a **primer** to the review: a short, plain-language
lesson on the ticket and the codebase concepts the diff leans on, so the reviewer gets up to speed through the review.
Everything else in `SKILL.md` runs unchanged.

## Who the primer is for

The reviewer is a competent developer who is new to this team's codebase and domain. They know their languages,
frameworks and general engineering. What they lack is the local map: the domain terms, who uses each product, how a
request travels through this team's systems, and why the code is shaped the way it is.

Teach the local map. Explain a domain term, a team convention or a piece of the architecture. Skip the general
programming concepts the reviewer already knows, unless this codebase uses one in an unusual way; then explain the
unusual part.

The voice is a senior colleague at a whiteboard: direct, concrete, plain words, short sentences. A **metaphor** earns
its place when it maps an unfamiliar domain idea onto something everyday, and it is tied straight back to the real
thing ("like a cloakroom ticket: the member holds the stub, and `hold_token` is the stub"). One metaphor per concept,
at most. Treat the reviewer as the expert they are in everything except this codebase.

## Budget

Learning rides alongside the review, so it spends the reviewer's attention sparingly:

- **The primer is under 300 words**, shown once, in step 2.
- **At most 4 concepts** in it: the ones the reviewer needs to read this diff. Further ones go to "Read later" in step 7.
- **One line per finding** in step 5, and only when the finding depends on domain knowledge.
- **Depth on demand.** End the primer with: "Ask me to explain any of these further, or anything in the diff." Go deeper
  only when asked.

## Sources and accuracy

Build the primer from the code at the head and the team docs (per the profile), with the glossary and architecture
pages first. Mark each claim the way the rest of the skill does: what you read in the code is `proven`, what comes only
from a doc is that doc's claim (name the page), and what you infer is `unverified`. Say "unknown" where neither the
code nor the docs answer. A simple explanation stays a true one: simplify by leaving detail out, and keep every
sentence correct.

**Spaced repetition.** Before writing the primer, read the "What I learned" sections of earlier review files in
`~/.claude/pr-reviews/`. A concept already covered gets one line ("You met the branch scope in #104: …") in place of
a fresh explanation, which frees room for a new concept.

## Step 2 addition: the primer

Show it before the usual briefing, in this shape:

1. **The ticket in one picture.** Two or three sentences: who uses this (in the profile's terms), what they are trying
   to do, what was missing or broken, and what changes for them after this PR. Add a metaphor here when the domain is
   unfamiliar.
2. **Concepts you'll meet in this diff.** Up to 4. For each: the term as the code spells it, a one-line plain meaning,
   a metaphor when it helps, the file where it lives, and the doc page to read later.
3. **The route through the code.** One arrow chain from where the user acts to where the data lands (for example
   `borrow screen → createLoan mutation → LoanService → loans table`), with the parts this PR changes in bold.
4. **The one thing to hold on to.** One sentence: the idea that makes the rest of the diff make sense.

Then give the usual briefing, and ask for the reviewer's own read as `SKILL.md` says. Their read is where the learning
sticks, so the primer gives them a map and leaves the reading to them.

On a **matching twin**, offer the primer as an option alongside the one-line approval.

## Step 3 addition

Add to the Correctness brief: "Also list, in under 100 words, the domain terms and conventions a newcomer would need to
understand your findings, each with the file that defines it." Use that list for step 5's context lines and for "Read
later".

## Step 5 addition

Under a finding that depends on domain knowledge, add one line: `Context: <why this matters here, in plain words>`. When
the reviewer asks for an explanation, explain from the code: open the file, show the call chain, and add a metaphor if
the idea is new to them.

## Step 7 addition

Add this section to the review file, after "Not posted". It is the reviewer's own notes: the posted text (summary,
inline and ticket comments) stays in the comment voice of `SKILL.md`.

```markdown
## What I learned (not posted)
- **<concept>**: <one-line meaning>. Lives in `<file>`. Read: `<doc page>`.
- ...

### Read later
- `<doc page or file>`: <one line on why>

### Gaps in the team docs
- <a term or behaviour the docs lack or contradict, with what the code says>
```

Then offer, in one line, to save these notes to the reviewer's notes app if one is set up (for example a `vault`
skill). A gap in the team docs is the reviewer's to raise: name it, and leave any change to the docs for them to ask
for.
