# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/abdurrohman69/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/abdurrohman69/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A small program that writes a reusable prompt formula to
`/output/entry.txt`: the text a developer pastes to an AI coding agent
to ship a clean, zero-bug TypeScript app in one pass.

Entered on [make.fun](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards

## Run

```sh
python3 main.py
```

Stdlib only, no network, deterministic. Writes `/output/entry.txt`
(override with `ENTRY_OUTPUT`). Exits non-zero if the formula is not
1–1000 characters of non-whitespace UTF-8 text. The output is the
prompt itself, ready to paste into an AI coding agent as-is.

## The formula

Six short blocks: role + mission with `[APP]` / `[FEATURES]` /
`[STACK]` placeholders, non-negotiable engineering rules (strict mode,
no `any` / casts / `ts-ignore`, explicit `Result<T, E>` error handling,
no TODOs or stubs), tests, a decide-don't-ask rule, a four-step verify
gate with proof, and a `[SCOPE=minimal|full]` variant.
