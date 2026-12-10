# Benchmark report example

Follow the format below when reporting a benchmark execution. This illustrative snapshot uses the Claude Code run to show completed, in-progress, and not-started batches; it is not the final result of that execution.

### Benchmark Hard12 — In progress

- **Benchmark execution:** `20261204-000551`
- **Dataset:** Hard12 `v1.0.3`
- **Harbor:** `0.27.0`
- **Agent:** Claude Code `2.1.336`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Execution mode:** Two tasks × 3 trials, up to 6 concurrent trials; MASC and req_llm run in separate batches
- **Planned tasks:** 12
- **Planned trials:** 36
- **Completed results:** 8/36

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| **Batch 01** |  |  |  |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Job artifacts](../jobs/hard12-claude-code-20261204-000551-batch01/) |
| `termenv-preserve-ansi-resets` | 3/3 | 1/3 | [Job artifacts](../jobs/hard12-claude-code-20261204-000551-batch01/) |
| **Batch 02** |  |  |  |
| `csstree-shorthand-expansion-compression` | 1/3 | 1/3 | [Job artifacts](../jobs/hard12-claude-code-20261204-000551-batch02/) |
| `marimo-team__marimo-9754-noleak` | 1/3 | 0/3 | [Job artifacts](../jobs/hard12-claude-code-20261204-000551-batch02/) |
| **Batch 03** |  |  |  |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` |  |  |  |
| `react-lead-form` |  |  |  |
| **Batch 04** |  |  |  |
| `happy-dom-deterministic-intersectionobserver` |  |  |  |
| `helm-array-merge-strategies` |  |  |  |
| **Batch 05a** |  |  |  |
| `jeong-sik__masc-13209` |  |  |  |
| **Batch 05b** |  |  |  |
| `agentjido__req_llm-908` |  |  |  |
| **Batch 06** |  |  |  |
| `batched-eval-parity` |  |  |  |
| `sqlfmt-create-table-ddl-formatting` |  |  |  |

Benchmark summary: **8/36 completed results; 5/36 trials passed so far**. Batch 01 is complete. Batch 02 is in progress, with one completed result per task. Batches 03–06 have not started; their result and evidence cells remain blank.

## Rules

- Use one table for all batches. Insert each batch label in the Task column as a group heading, followed by one row per task. Update partial results as execution progresses.
- Leave Completed results, Passed, and Evidence blank for tasks that have not started.
- For tasks in progress, show the verified partial counts against the planned total (for example, Completed results `1/3` and Passed `1/3`) and link to available evidence.
- Completed results means completed trials with a valid reward (0 or 1), out of the planned trials.
- Passed means trials with reward 1, out of the planned trials. Keep the planned denominator while results are pending.
- Installation failures and other errors without a valid result do not count as completed results or as reward 0. Describe incidents and link to their evidence.
- Preserve all attempts, including errors and replacements, in the corresponding task reports. Identify replacements and their authorization; do not select the best rewards retrospectively.
- Link each task row to its task report, following [Task report example]. Keep batch summaries in this table; do not create separate batch report files.
- Mark the benchmark as In progress or Paused while required results are missing. Mark it Completed only when every task has its planned number of valid completed results.
- Exclude warm-up runs and diagnostics from the benchmark totals and identify them explicitly.
- These totals are your aggregation of trial results, not additional fields supplied by Harbor.

The links above point to existing original jobs for this example. In a new execution, link to `tasks/<task-id>/<task-id>.md` as specified in [Run the full Hard12 benchmark].
