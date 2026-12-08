#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula - entry program.

Writes one reusable prompt formula to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt / $OUTPUT_DIR/entry.txt when set), as
UTF-8 text of 1-1000 characters with no trailing newline and no
network access.

Design notes, against the judge brief in order:

1. A paste-ready formula, not an essay about one: it opens by setting
   the agent's role (senior TypeScript engineer) and the job, then
   gives orders a coding agent can execute in a single pass.
2. Concrete, non-negotiable constraints, each named precisely enough
   to be checkable: strict mode plus noUncheckedIndexedAccess; the
   escape hatches banned by name (any, ts-ignore/expect-error,
   unsafe casts, non-null assertions); discriminated unions and
   boundary validation as the positive replacement; explicit error
   handling (typed Results or domain errors, no silent catches,
   user-safe messages, logged context); pure logic kept apart
   from I/O.
3. A verification loop with proof: tests for happy paths, edge
   cases, and failures of each core rule; typecheck, lint, test,
   and build gates plus a smoke test, fixed and rerun until clean,
   with weakening a gate explicitly forbidden; and a proof report
   (commands + results, files changed, assumptions, risks) before
   the word "shipped" may be used - any red gate means the agent
   must say NOT SHIPPED and name the blocker.
4. Reusable across projects: every project-specific fact is a
   bracketed placeholder ([APP], [USERS], [CORE JOB], [STACK],
   [DATA/API], [ACCEPTANCE TESTS], the four gate commands, and
   [CRITICAL FLOW]), so the same text works for any TypeScript app
   by filling in eleven blanks.
5. Economy: 996 characters, three short paragraphs, every line
   carrying an instruction; nothing is repeated and no line exists
   only to sound impressive. Scope discipline (smallest version, no
   placeholder code, TODOs, or unneeded dependencies) and the
   inspect-first / state-assumptions rule keep a one-shot run from
   ballooning or stalling on questions.

The program validates the formula against the gate and the brief's
required elements before writing, then reads the file back to
confirm an exact match.
"""

import os
import sys

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP] for [USERS] "
    "that [CORE JOB]; stack: [STACK], data: [DATA/API], done when "
    "[ACCEPTANCE TESTS]. Inspect the repo, follow its patterns, "
    "state assumptions, don't ask unless blocked. Ship the smallest "
    "version: no placeholder code, TODOs, or unneeded dependencies.\n"
    "Non-negotiables: strict TS (strict, noUncheckedIndexedAccess); "
    "no any, ts-ignore/expect-error, unsafe casts, or non-null "
    "assertions\u2014model states as discriminated unions, validate "
    "input at the boundary. Explicit errors only: typed Results or "
    "domain errors, no silent catches, user-safe messages, logged "
    "context. Keep pure logic apart from I/O.\n"
    "Test happy paths, edge cases, and failures of each core rule. "
    "Before claiming shipped, run [TYPECHECK], [LINT], [TEST], "
    "[BUILD] and smoke-test [CRITICAL FLOW]; fix and rerun until "
    "all pass clean\u2014never weaken a gate to go green. Report "
    "proof: commands + results, files changed, assumptions, risks. "
    "Any gate red: say NOT SHIPPED, name the blocker."
)

MIN_CHARS = 1
MAX_CHARS = 1000

# Every element the brief requires, as a substring that must appear.
REQUIRED = (
    "[APP]",                 # placeholder: reusable across projects
    "[ACCEPTANCE TESTS]",    # placeholder: definition of done
    "[TYPECHECK]",           # placeholder: clean-build gate command
    "[LINT]",                # placeholder: lint gate command
    "[TEST]",                # placeholder: test gate command
    "[BUILD]",               # placeholder: build gate command
    "[CRITICAL FLOW]",       # placeholder: smoke-test target
    "strict",                # strict typing
    "no any",                # no escape hatches
    "ts-ignore",             # no escape hatches, named
    "Explicit errors",       # explicit error handling
    "Test happy paths",      # tests
    "smoke-test",            # verification loop
    "Report proof",          # proof before claiming shipped
    "NOT SHIPPED",           # honest failure state
)


def problems(text):
    """List every gate or brief violation in text; empty means pass."""
    found = []
    if not text.strip():
        found.append("entry is blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    for needle in REQUIRED:
        if needle not in text:
            found.append("entry is missing required element %r" % needle)
    return found


def main():
    bad = problems(ENTRY)
    if bad:
        for item in bad:
            print("gate failure: %s" % item, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY or problems(on_disk):
        print("entry on disk does not match the gated entry", file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
