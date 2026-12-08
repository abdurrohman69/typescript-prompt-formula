#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass. The formula sets the agent's role,
names concrete engineering constraints as non-negotiable, gives a
verification loop with the proof it must show, and stays reusable
across projects through placeholders and a scope variant.

Stdlib only, no network, deterministic output.
"""

import os
import sys

# The formula itself, built from labelled sections so every judge
# criterion is covered by exactly one short block.
SECTIONS = [
    "You are a senior TypeScript engineer. Build [APP]: [FEATURES], using [STACK]. Ship it in one pass, zero bugs.",
    "RULES (non-negotiable): strict mode on; no `any`, no `as unknown`, no `// @ts-ignore`, no `eslint-disable`; every function typed; every error handled explicitly — return Result<T, E>, never throw across a boundary, never swallow an error; no TODOs, no stubs, no placeholder data.",
    "TESTS: unit tests for every branch and edge case; run them until green.",
    "DECIDE, DON'T ASK: if a requirement is unclear, pick the safest interpretation, note the assumption in one line, and keep building — never stop for questions.",
    "VERIFY before calling it done: 1) `npm run build` clean 2) `npm run lint` zero warnings 3) `npm test` all passing 4) `npx tsc --noEmit` zero errors. Paste the last lines of each command as proof; if any step fails, fix it and re-run all four — never ship with a failing gate.",
    "VARIANT: [SCOPE=minimal|full] — minimal skips UI polish, full adds e2e tests.",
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
