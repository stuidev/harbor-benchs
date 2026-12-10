# Task report example

Follow the format below when reporting a task.

### Task datacurve/termenv-preserve-ansi-resets — Completed

- **Benchmark execution:** `20261204-000551`
- **Agent:** Claude Code `2.1.336`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Job:** `hard12-claude-code-20261204-000551-batch01`
- **Planned trials:** 3
- **Completed results:** 3/3

| Trial | Status | Reward | Functional tests | Regression tests | Exception | Evidence |
|---|---|---|---|---|---|---|
| `7YFct3j` | Completed | 0 | 32/35 | 87/87 |  | [result.json](../jobs/hard12-claude-code-20261204-000551-batch01/termenv-preserve-ansi-resets__7YFct3j/result.json) |
| `Akm4Ewi` | Completed | 0 | 29/35 | 87/87 |  | [result.json](../jobs/hard12-claude-code-20261204-000551-batch01/termenv-preserve-ansi-resets__Akm4Ewi/result.json) |
| `azsicGF` | Completed | 1 | 35/35 | 87/87 |  | [result.json](../jobs/hard12-claude-code-20261204-000551-batch01/termenv-preserve-ansi-resets__azsicGF/result.json) |

#### Usage

| Trial | Total time | Input tokens | Cache tokens | Output tokens | Total tokens |
|---|---|---|---|---|---|
| `7YFct3j` | 7:26 | 2,050,211 | 2,015,104 | 54,300 | 2,104,511 |
| `Akm4Ewi` | 7:39 | 2,188,475 | 2,149,760 | 62,261 | 2,250,736 |
| `azsicGF` | 8:17 | 3,868,513 | 3,820,800 | 65,295 | 3,933,808 |

Task summary: **1/3 trials passed**. All three have valid rewards and no recorded exceptions.

## Rules

- Include every attempt in the trials table, including errors and replacements.
- Count only completed trials with a valid reward (0 or 1) toward the planned total.
- Installation failures and other errors without a valid result do not count; do not record them as reward 0.
- Use `pending` for results not yet available.
- Calculate Total time as `finished_at - started_at` from the trial result, including setup, agent execution, and verification. Display it as min:sec, rounded to the nearest second; use `pending` until the trial finishes.
- Read token counts from `agent_result.n_input_tokens`, `n_cache_tokens`, and `n_output_tokens`. Use `not reported` when unavailable, not zero.
- In this Claude Code example, Total tokens is input plus output; cache tokens are already included in input and must not be added again. Verify the evaluated adapter's accounting before applying this calculation to other agents.
- Leave the Exception cell blank when there is no exception.
- Show only the trial suffix in the Trial column; keep the full path in the evidence link.
- Read values from the original trial `result.json`. Functional and regression counts in this example use `f2p_passed` / `f2p_total` and `p2p_passed` / `p2p_total`; adapt these columns to the fields reported by each task's verifier.
- In a new execution, link to the copied `trials/<trial-id>/result.json` beside the task report, as specified in [Run the full Hard12 benchmark]. The example links above point to existing original artifacts. Record every source job ID if replacements use another job.
