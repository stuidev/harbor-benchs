# Task termenv-preserve-ansi-resets — Completed

- **Benchmark execution:** `20261206-125508`
- **Agent:** Skiller `0.1.0b58`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-skiller-20261206-125508-batch01`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `6Wu9nva` | Completed | 0 | 30/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__6Wu9nva/result.json) · [verifier](trials/termenv-preserve-ansi-resets__6Wu9nva/verifier/) |
| `kwZjUAV` | Completed | 0 | 34/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__kwZjUAV/result.json) · [verifier](trials/termenv-preserve-ansi-resets__kwZjUAV/verifier/) |
| `Kk8e9ga` | Completed | 0 | 32/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__Kk8e9ga/result.json) · [verifier](trials/termenv-preserve-ansi-resets__Kk8e9ga/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `6Wu9nva` | 6:02 | 2,304,737 | 2,277,632 | 52,507 | 2,357,244 | not reported |
| `kwZjUAV` | 7:31 | 4,026,473 | 3,992,320 | 69,818 | 4,096,291 | not reported |
| `Kk8e9ga` | 5:27 | 1,716,080 | 1,688,192 | 46,252 | 1,762,332 | not reported |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **0/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
