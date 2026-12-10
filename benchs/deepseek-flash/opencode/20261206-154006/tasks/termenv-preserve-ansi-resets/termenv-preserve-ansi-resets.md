# Task termenv-preserve-ansi-resets — Completed

- **Benchmark execution:** `20261206-154006`
- **Agent:** OpenCode `1.19.6`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-opencode-20261206-154006-batch01`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `kaa5qaa` | Completed | 0 | 28/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__kaa5qaa/result.json) · [verifier](trials/termenv-preserve-ansi-resets__kaa5qaa/verifier/) |
| `jQ7x4DM` | Completed | 0 | 30/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__jQ7x4DM/result.json) · [verifier](trials/termenv-preserve-ansi-resets__jQ7x4DM/verifier/) |
| `BN5kyY6` | Completed | 0 | 30/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__BN5kyY6/result.json) · [verifier](trials/termenv-preserve-ansi-resets__BN5kyY6/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `kaa5qaa` | 7:31 | 3,359,287 | 3,296,640 | 12,602 | 3,371,889 | 0.05989377 |
| `jQ7x4DM` | 6:57 | 2,716,297 | 2,675,072 | 13,511 | 2,729,808 | 0.054171366000000006 |
| `BN5kyY6` | 6:16 | 2,271,157 | 2,243,072 | 12,165 | 2,283,322 | 0.04281336600000001 |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **0/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
