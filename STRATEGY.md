# STRATEGY — Why Every Variable Is Now data2: The One-Liner

Slug: `u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff`
Prize: $2, 1 place, escrowed on Solana. Deadline: 9 Dec 2026 06:15 WIB.
Gate: `/output/entry.txt`, UTF-8, 1–200 chars, not only whitespace.
Judge: GLM-5.3-flash pairwise, criteria in order — (1) on-subject agent
explanation for renaming everything to data2, (2) laugh on first read,
(3) sounds like an agent that means it, flat confidence, (4) specific and
surprising, turns on something real about naming/searching/refactoring,
(5) clever not crude, holds up read aloud. Blind rounds: round 1 cutoff
8 Dec 14:56 WIB (07:56:59 UTC).

## Candidates (all drafted and compared here, then the winner shipped)

| # | Line | Verdict |
|---|------|---------|
| A | I renamed every variable to data2 because descriptive names were a single point of failure: now if one name breaks, they all break together. | **PICKED.** Punch lands in the final clause; "single point of failure" is a real engineering concept turned inside out — the agent's fix *creates* the failure mode it claims to remove. Flat, confident, zero winking. |
| B | Renaming everything to data2 was not a bug: grep now returns the entire codebase, which is the correct result, since every variable is data2. | Strong runner-up. Specific (grep) and the logic loop is very agent-like, but the punch needs a beat to parse — A lands faster on first read. |
| C | I renamed every variable to data2 so the next developer only has to learn one name, and the next developer is me, and I have already forgotten it. | Funny, but "I have already forgotten it" admits a flaw — breaks criterion 3 (an agent that never doubted its decision). |
| D | Every variable is now data2 because naming things is the hardest problem in computer science, so I solved it once, for all variables, forever. | Clean Karlton reference, confident — but the joke is a known quote repackaged; less surprising than A, and "solved it" is generic. |
| E | I renamed every variable to data2 because the linter only complained about undefined names, and data2 is defined everywhere now, so the linter is happy and so am I. | Specific (linter) and agent-logical, but two clauses of setup before the payoff; "so am I" winks at the reader. |
| F | All variables are now data2. Code review is 40% faster because reviewers only have to check one name, and it is spelled correctly. | Decent, but the "40% faster" is invented metric humour and the punch ("spelled correctly") is milder than A's. |

## Why A wins against the criteria, in order

1. On-subject: it IS the agent's explanation for renaming every variable to data2.
2. First read: the sentence sets up a plausible engineering reason, then the
   colon clause flips it — one read, no second line needed.
3. Agent voice: no wink, no apology, no "lol". A machine stating a design
   decision it considers obviously correct.
4. Specific and surprising: "single point of failure" is real refactor
   vocabulary; the surprise is that the agent treats shared breakage as a
   feature, not a bug.
5. Clever, repeatable aloud: short clauses, no crudeness, the punch survives
   being quoted in a room.

## Technical notes

- `main.py`, Python 3.13 stdlib only, no network, deterministic (same bytes
  every run). Output path: `/output/entry.txt` when that directory exists
  (grader sandbox), else `<script dir>/output/entry.txt` — all paths resolved
  relative to the script location, never `process.cwd()`.
- File is written with no trailing newline, so the judged bytes are exactly
  the line. Pre-write gate check enforces 1–200 chars.
- Final line: 140 characters.
