# Task batched-eval-parity — Completed

- **Benchmark execution:** `20261204-000551`
- **Agent:** Claude Code `2.1.336`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-claude-code-20261204-000551-batch06`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `Ebitqyw` | Completed | 0 | not reported | not reported |  | [result.json](trials/batched-eval-parity__Ebitqyw/result.json) · [verifier](trials/batched-eval-parity__Ebitqyw/verifier/) |
| `paCAzSu` | Completed | 1 | not reported | not reported |  | [result.json](trials/batched-eval-parity__paCAzSu/result.json) · [verifier](trials/batched-eval-parity__paCAzSu/verifier/) |
| `WM7jz8K` | Completed | 1 | not reported | not reported |  | [result.json](trials/batched-eval-parity__WM7jz8K/result.json) · [verifier](trials/batched-eval-parity__WM7jz8K/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `Ebitqyw` | 21:32 | 9,556,018 | 9,478,144 | 145,113 | 9,701,131 | 8.756267000000001 |
| `paCAzSu` | 23:47 | 17,472,692 | 17,386,880 | 166,715 | 17,639,407 | 13.290375000000004 |
| `WM7jz8K` | 25:33 | 8,949,179 | 8,876,672 | 142,147 | 9,091,326 | 8.354546 |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **2/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
