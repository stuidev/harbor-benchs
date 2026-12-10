# Batch report example

Use this skill to write a batch summary using the example below. Replace example values with verified execution data. In the full benchmark procedure, keep batch summaries in `bench.md` as shown in [Benchmark report example]; do not create a separate batch report file.

### Batch 01 — Completed

- **Benchmark execution:** `20261204-000551`
- **Agent:** Claude Code `2.1.336`
- **Model and provider:** `deepseek-flash`, DeepSeek
- **Job:** `hard12-claude-code-20261204-000551-batch01`
- **Planned tasks:** 2
- **Planned trials:** 6
- **Completed results:** 6/6

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Job artifacts](../jobs/hard12-claude-code-20261204-000551-batch01/) |
| `termenv-preserve-ansi-resets` | 3/3 | 1/3 | [Job artifacts](../jobs/hard12-claude-code-20261204-000551-batch01/) |

Batch summary: **4/6 trials passed**. Both tasks have three completed results with valid rewards. No recorded exceptions.

## Rules

- Add one row per task in the batch and update partial results as they become available.
- Completed results means completed trials with a valid reward (0 or 1), out of the planned trials.
- Passed means trials with reward 1, out of the planned trials; do not reduce the denominator while trials are pending.
- Installation failures and other errors without a valid result do not count as completed results or as reward 0. Describe them in the batch summary and link to their evidence.
- Preserve all attempts, including errors and replacements, in the corresponding [Task report example].
- Link to original Harbor evidence or the corresponding task report. If the batch uses multiple jobs, list all job IDs and their evidence.
- Mark the batch as In progress or Paused while required results are missing; mark it Completed only when every task has its planned number of valid completed results.
- These totals are your aggregation of trial results, not additional fields supplied by Harbor.
