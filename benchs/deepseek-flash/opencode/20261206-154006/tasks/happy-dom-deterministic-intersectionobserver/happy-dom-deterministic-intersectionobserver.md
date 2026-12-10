# Task happy-dom-deterministic-intersectionobserver — Completed

- **Benchmark execution:** `20261206-154006`
- **Agent:** OpenCode `1.19.6`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-opencode-20261206-154006-batch03`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `MmatwFE` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__MmatwFE/result.json) · [verifier](trials/happy-dom-deterministic-intersec__MmatwFE/verifier/) |
| `Ja7iUvE` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__Ja7iUvE/result.json) · [verifier](trials/happy-dom-deterministic-intersec__Ja7iUvE/verifier/) |
| `g2pqkLN` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__g2pqkLN/result.json) · [verifier](trials/happy-dom-deterministic-intersec__g2pqkLN/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `MmatwFE` | 7:06 | 4,268,857 | 4,170,368 | 13,827 | 4,282,684 | 0.056160653999999983 |
| `Ja7iUvE` | 10:37 | 4,630,082 | 4,549,632 | 16,164 | 4,646,246 | 0.063980796 |
| `g2pqkLN` | 12:55 | 7,774,983 | 7,656,960 | 23,335 | 7,798,318 | 0.07986332999999997 |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **3/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
