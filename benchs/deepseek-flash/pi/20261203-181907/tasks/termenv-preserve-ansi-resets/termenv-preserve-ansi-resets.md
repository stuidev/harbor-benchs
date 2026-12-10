# Task termenv-preserve-ansi-resets — Completed

- **Benchmark execution:** `20261203-181907`
- **Agent:** Pi `1.8.0`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-pi-20261203-181907-batch01`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `HFot7iC` | Completed | 0 | 30/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__HFot7iC/result.json) · [verifier](trials/termenv-preserve-ansi-resets__HFot7iC/verifier/) |
| `GKGHTVw` | Completed | 0 | 32/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__GKGHTVw/result.json) · [verifier](trials/termenv-preserve-ansi-resets__GKGHTVw/verifier/) |
| `FiCdnEQ` | Completed | 0 | 34/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__FiCdnEQ/result.json) · [verifier](trials/termenv-preserve-ansi-resets__FiCdnEQ/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `HFot7iC` | 8:32 | 2,980,290 | 2,920,448 | 67,457 | 3,047,747 | not reported |
| `GKGHTVw` | 8:47 | 2,096,307 | 2,065,920 | 69,696 | 2,166,003 | not reported |
| `FiCdnEQ` | 8:32 | 1,927,518 | 1,897,600 | 64,024 | 1,991,542 | not reported |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **0/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
