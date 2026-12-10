# Task termenv-preserve-ansi-resets — Completed

- **Benchmark execution:** `20261204-000551`
- **Agent:** Claude Code `2.1.336`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-claude-code-20261204-000551-batch01`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `azsicGF` | Completed | 1 | 35/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__azsicGF/result.json) · [verifier](trials/termenv-preserve-ansi-resets__azsicGF/verifier/) |
| `7YFct3j` | Completed | 0 | 32/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__7YFct3j/result.json) · [verifier](trials/termenv-preserve-ansi-resets__7YFct3j/verifier/) |
| `Akm4Ewi` | Completed | 0 | 29/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__Akm4Ewi/result.json) · [verifier](trials/termenv-preserve-ansi-resets__Akm4Ewi/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `azsicGF` | 8:17 | 3,868,513 | 3,820,800 | 65,295 | 3,933,808 | 3.78134 |
| `7YFct3j` | 7:26 | 2,050,211 | 2,015,104 | 54,300 | 2,104,511 | 2.5405869999999995 |
| `Akm4Ewi` | 7:39 | 2,188,475 | 2,149,760 | 62,261 | 2,250,736 | 2.82498 |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **1/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
