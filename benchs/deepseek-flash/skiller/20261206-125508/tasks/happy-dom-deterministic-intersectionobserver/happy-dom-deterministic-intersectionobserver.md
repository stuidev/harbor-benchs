# Task happy-dom-deterministic-intersectionobserver — Completed

- **Benchmark execution:** `20261206-125508`
- **Agent:** Skiller `0.1.0b58`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Planned trials:** 3
- **Completed results:** 3/3
- **Source jobs:**
  - `hard12-skiller-20261206-125508-batch04`

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---:|---|---|---|---|
| `gya3NMt` | Completed | 0 | 13/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__gya3NMt/result.json) · [verifier](trials/happy-dom-deterministic-intersec__gya3NMt/verifier/) |
| `3LZZDJ9` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__3LZZDJ9/result.json) · [verifier](trials/happy-dom-deterministic-intersec__3LZZDJ9/verifier/) |
| `Fj27QDS` | Completed | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__Fj27QDS/result.json) · [verifier](trials/happy-dom-deterministic-intersec__Fj27QDS/verifier/) |

## Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens | Recorded cost (USD) |
|---|---|---:|---:|---:|---:|---|
| `gya3NMt` | 10:55 | 3,624,466 | 3,574,912 | 64,385 | 3,688,851 | not reported |
| `3LZZDJ9` | 15:45 | 6,455,099 | 6,389,888 | 76,446 | 6,531,545 | not reported |
| `Fj27QDS` | 16:38 | 4,792,143 | 4,736,384 | 77,959 | 4,870,102 | not reported |

Input includes cache; total tokens = input + output. Total time includes setup, agent execution, and verification. Recorded costs are Harbor values, not verified provider billing.

Task summary: **2/3 trials passed**. Attempts without valid rewards are excluded from the three counted results.

Full trial IDs, original job UUIDs, and original host paths remain unchanged in the selected evidence. See the [execution report](../../bench.md) for configuration and exclusions.
