# Task happy-dom-deterministic-intersectionobserver — Completed

- **Benchmark execution:** `20261204-000551`
- **Agent:** Claude Code `2.1.336`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-claude-code-20261204-000551-batch04`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `j68KRJU` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__j68KRJU/result.json) · [verifier](trials/happy-dom-deterministic-intersec__j68KRJU/verifier/) |
| `i6zYJYM` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__i6zYJYM/result.json) · [verifier](trials/happy-dom-deterministic-intersec__i6zYJYM/verifier/) |
| `JXv8iMu` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__JXv8iMu/result.json) · [verifier](trials/happy-dom-deterministic-intersec__JXv8iMu/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `j68KRJU` | 13:32 | 5,419,005 | 5,334,528 | 67,598 | 5,486,603 | 4.779598999999999 |
| `i6zYJYM` | 15:29 | 6,564,854 | 6,491,392 | 68,704 | 6,633,558 | 5.330605999999999 |
| `JXv8iMu` | 10:36 | 5,229,002 | 5,160,448 | 64,649 | 5,293,651 | 4.539219 |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **3/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
