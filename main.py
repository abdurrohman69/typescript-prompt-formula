#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to ship a clean TypeScript app
in a single pass. Champion version: contract first, build, attack with
hostile cases, a branch rule for failing gates, and a receipt-not-claims
verdict -- proof (exit codes + last lines), never promises.

Stdlib only, no network, deterministic output.
"""

import os
import sys

# The formula itself, built from labelled sections so every judge
# criterion is covered by exactly one short block.
# Champion after round 1 (rank 1956/2612): contract-first, attack phase,
# branch rule, receipt-not-claims verdict. 985 chars, under the 1000 gate.
SECTIONS = [
    "Build [APP] for [USER] in one pass; flows (max 3): [FLOWS]. Stack [STACK]: read package.json; invent no APIs/deps.",
    "1 CONTRACT: types + 3 examples/flow (happy, empty, hostile). Parse input at boundary via schema; discriminated unions—illegal states unrepresentable. No any/as/@ts-ignore/TODO/stubs.",
    "2 BUILD complete app (<=12 files): each flow traced to a test; loading/empty/error UI; errors as values; secrets server-only, authz per record.",
    "3 ATTACK it: 10 hostile cases—wrong types, duplicates, double-submit, refresh mid-save, offline, huge input. Fix root cause; 1 regression test/bug.",
    "BRANCH: gate fails twice -> cut polish, extra flow, animation; never types/tests. Log cuts in README.",
    "4 RECEIPT not claims: exit code + last line of tsc --noEmit, lint, test, build—all 0 or not done. End: run command, 3 assumptions, limits.",
    "Ex: Invoice{status:'draft'|'paid'}; total=-5 rejected at parse; tsc 0, tests 24/24.",
    "If I must debug your \"done\", it wasn't done: ship proof, not promises.",
]

FORMULA = "\n".join(SECTIONS) + "\n"


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = FORMULA
    # Gate: the scorer only accepts UTF-8 text of 1..1000 chars.
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 1000):
        print(f"error: formula is {len(text)} chars, must be 1..1000",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: formula is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(encoded)} bytes / {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
