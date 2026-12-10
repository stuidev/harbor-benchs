# Task claude-code-by-agents-recursive-delegation — Completed

- **Benchmark execution:** `20261203-181907`
- **Agent:** Pi `1.8.0`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-pi-20261203-181907-batch01`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `kuogCTT` | Completed | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__kuogCTT/result.json) · [verifier](trials/claude-code-by-agents-recursive__kuogCTT/verifier/) |
| `Hw4Bg4F` | Completed | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__Hw4Bg4F/result.json) · [verifier](trials/claude-code-by-agents-recursive__Hw4Bg4F/verifier/) |
| `B44iRmC` | Completed | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__B44iRmC/result.json) · [verifier](trials/claude-code-by-agents-recursive__B44iRmC/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `kuogCTT` | 5:44 | 2,463,792 | 2,404,992 | 43,042 | 2,506,834 | not reported |
| `Hw4Bg4F` | 6:07 | 1,951,857 | 1,901,312 | 39,799 | 1,991,656 | not reported |
| `B44iRmC` | 6:07 | 1,855,837 | 1,789,056 | 36,342 | 1,892,179 | not reported |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **3/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
