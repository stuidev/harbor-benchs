# Task batched-eval-parity — Completed

- **Benchmark execution:** `20261206-125508`
- **Agent:** Skiller `0.1.0b58`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-skiller-20261206-125508-batch06`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `GTe3mMg` | Completed | 1 | not reported | not reported |  | [result.json](trials/batched-eval-parity__GTe3mMg/result.json) · [verifier](trials/batched-eval-parity__GTe3mMg/verifier/) |
| `HMbDaik` | Completed | 0 | not reported | not reported |  | [result.json](trials/batched-eval-parity__HMbDaik/result.json) · [verifier](trials/batched-eval-parity__HMbDaik/verifier/) |
| `qU8hM4J` | Completed | 0 | not reported | not reported |  | [result.json](trials/batched-eval-parity__qU8hM4J/result.json) · [verifier](trials/batched-eval-parity__qU8hM4J/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `GTe3mMg` | 18:00 | 8,064,690 | 7,994,752 | 123,324 | 8,188,014 | not reported |
| `HMbDaik` | 14:55 | 10,352,038 | 10,280,448 | 123,139 | 10,475,177 | not reported |
| `qU8hM4J` | 15:43 | 7,392,965 | 7,326,848 | 120,685 | 7,513,650 | not reported |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **1/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
