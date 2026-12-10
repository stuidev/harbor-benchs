# Task batched-eval-parity — Completed

- **Benchmark execution:** `20261203-181907`
- **Agent:** Pi `1.8.0`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-pi-20261203-181907-batch06`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `N7dbRus` | Completed | 0 | not reported | not reported |  | [result.json](trials/batched-eval-parity__N7dbRus/result.json) · [verifier](trials/batched-eval-parity__N7dbRus/verifier/) |
| `XZ4pWrX` | Completed | 0 | not reported | not reported |  | [result.json](trials/batched-eval-parity__XZ4pWrX/result.json) · [verifier](trials/batched-eval-parity__XZ4pWrX/verifier/) |
| `ReHnBWn` | Completed | 0 | not reported | not reported |  | [result.json](trials/batched-eval-parity__ReHnBWn/result.json) · [verifier](trials/batched-eval-parity__ReHnBWn/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `N7dbRus` | 11:21 | 4,216,397 | 4,168,832 | 90,834 | 4,307,231 | not reported |
| `XZ4pWrX` | 4:00 | 325,338 | 274,944 | 21,534 | 346,872 | not reported |
| `ReHnBWn` | 4:25 | 287,266 | 262,272 | 25,827 | 313,093 | not reported |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **0/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
