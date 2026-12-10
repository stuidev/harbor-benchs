# Task batched-eval-parity — Completed

- **Benchmark execution:** `20261206-154006`
- **Agent:** OpenCode `1.19.6`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-opencode-20261206-154006-batch04`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `3HkfTUA` | Completed | 0 | not reported | not reported | NonZeroAgentExitCodeError | [result.json](trials/batched-eval-parity__3HkfTUA/result.json) · [verifier](trials/batched-eval-parity__3HkfTUA/verifier/) · [exception](trials/batched-eval-parity__3HkfTUA/exception.txt) |
| `BdzvVGt` | Completed | 1 | not reported | not reported | NonZeroAgentExitCodeError | [result.json](trials/batched-eval-parity__BdzvVGt/result.json) · [verifier](trials/batched-eval-parity__BdzvVGt/verifier/) · [exception](trials/batched-eval-parity__BdzvVGt/exception.txt) |
| `VKKS5cr` | Completed | 1 | not reported | not reported | NonZeroAgentExitCodeError | [result.json](trials/batched-eval-parity__VKKS5cr/result.json) · [verifier](trials/batched-eval-parity__VKKS5cr/verifier/) · [exception](trials/batched-eval-parity__VKKS5cr/exception.txt) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `3HkfTUA` | 21:23 | 10,269,742 | 10,193,152 | 27,243 | 10,296,985 | 0.12113775599999999 |
| `BdzvVGt` | 19:38 | 6,546,060 | 6,486,784 | 23,088 | 6,569,148 | 0.09589555200000002 |
| `VKKS5cr` | 29:50 | 10,864,421 | 10,797,056 | 36,045 | 10,900,466 | 0.12158071800000002 |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **2/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

## Incidents and provenance

All three attempts have NonZeroAgentExitCodeError but completed verification; their rewards 1, 0, 1 are retained without replacement. Output EPIPE was confirmed for BdzvVGt and 3HkfTUA; verifier tests passed 5/5, 1/5, and 5/5 respectively.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
