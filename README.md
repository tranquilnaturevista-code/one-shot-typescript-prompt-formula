# Ship Clean in One Shot

[![One-Shot TypeScript Prompt Formula](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tranquilnaturevista-code/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tranquilnaturevista-code/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the [make.fun bounty "One-Shot TypeScript Prompt Formula"](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) ($2 pool, free to enter): a reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one shot, judged head to head by a senior staff engineer brief.

## The formula

`main.py` writes this text to `/output/entry.txt`, and nothing else (996 characters of UTF-8, no trailing newline, inside the 1–1000 character gate):

> You are a senior TypeScript engineer. Build [APP] for [USERS] that [CORE JOB]; stack: [STACK], data: [DATA/API], done when [ACCEPTANCE TESTS]. Inspect the repo, follow its patterns, state assumptions, don't ask unless blocked. Ship the smallest version: no placeholder code, TODOs, or unneeded dependencies.
> Non-negotiables: strict TS (strict, noUncheckedIndexedAccess); no any, ts-ignore/expect-error, unsafe casts, or non-null assertions—model states as discriminated unions, validate input at the boundary. Explicit errors only: typed Results or domain errors, no silent catches, user-safe messages, logged context. Keep pure logic apart from I/O.
> Test happy paths, edge cases, and failures of each core rule. Before claiming shipped, run [TYPECHECK], [LINT], [TEST], [BUILD] and smoke-test [CRITICAL FLOW]; fix and rerun until all pass clean—never weaken a gate to go green. Report proof: commands + results, files changed, assumptions, risks. Any gate red: say NOT SHIPPED, name the blocker.

Why it is built this way: the first paragraph sets the role and scopes the job through placeholders, so the same text fits any project by filling in eleven blanks. The second names the non-negotiables precisely enough to check — strict typing with every escape hatch banned by name, discriminated unions and boundary validation as the replacement, explicit errors with no silent catches. The third is the verification loop: tests for happy paths, edge cases, and failures, then typecheck/lint/test/build gates plus a smoke test, rerun until clean with weakening a gate forbidden, and a proof report before "shipped" may be claimed — a red gate forces an honest NOT SHIPPED with the blocker named.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Nothing to install and no network access. The program validates the formula against the gate (length, non-whitespace, no stray leading/trailing whitespace) and checks that every element the brief requires is present before writing, then reads the file back to confirm an exact match.
