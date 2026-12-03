# Run the full Hard12 benchmark

Evaluate all 12 Hard12 tasks with three independent trials per task: **36 runs**. Batches can be organized according to the available hardware.

The following durations are estimates based on Skiller runs with DeepSeek V4.1 Flash 1017 and the limits described in the [Hard12 guide](use-hard12-harbor.md). They assume images are available; image downloads are not included.

## One task × 3 trials

Run one task at a time, with its three trials in parallel. Start the next task after all three evaluations finish. Maximum concurrency: **3 trials**.

| Batch | Task | Estimated duration |
|---|---|---:|
| 1 | Batched eval parity | 24 min |
| 2 | React lead form | 15 min |
| 3 | Recursive delegation | 8 min |
| 4 | CSS tree | 12 min |
| 5 | Happy DOM | 22 min |
| 6 | Helm | 21 min |
| 7 | SQLfmt | 25 min |
| 8 | Termenv | 9 min |
| 9 | Marimo | 15 min |
| 10 | MASC | 24 min |
| 11 | req_llm | 24 min |
| 12 | Navidrome | 18 min |

**Recommended allowance: 4–4.5 hours.** The unrounded observed durations total approximately 3 h 32 min; allow extra time for variation and coordination.

## Two tasks × 3 trials: 6 trials per batch

Run two tasks of similar duration, with three independent trials per task. Start the next pair after all six evaluations finish. Maximum concurrency: **6 trials**.

| Batch | Tasks | Estimated duration |
|---|---|---:|
| 1 | Recursive delegation + Termenv | 9 min |
| 2 | CSS tree + Marimo | 15 min |
| 3 | React lead form + Navidrome | 18 min |
| 4 | Helm + Happy DOM | 22 min |
| 5 | MASC + req_llm | 24 min |
| 6 | Batched eval parity + SQLfmt | 25 min |

**Suggested allowance: 2.5–3 hours.** The calculated baseline is approximately 1 h 52 min, using the longer duration in each pair. This is a projection, not a measurement of these six batches running together.

This mode requires resources for six trials and any overlapping verifiers. Check CPU, RAM, and disk before each batch; contention may increase execution time.

## Agent-supervised execution

Choose one of the modes above and keep the model, wheel, instructions, and limits unchanged throughout the series. Prepare runs according to the [adapter guide](use-harbor-adapter.md), with three trials per task.

The agent must have an alarm mechanism that resumes supervision; stating an intention in a response does not schedule a check.

1. **Launch the batch.** Check resources, select only its tasks, and record job IDs and the start time.
2. **Schedule a check at T/3.** T is the estimated batch duration; for pairs, use the longer of the two tasks. For example, T = 24 min means a check in 8 min.
3. **Check when the alarm fires.** Inspect results, exceptions, progress, and resources. If execution continues without incidents, schedule another check in T/3.
4. **Close the batch.** Wait for solution work and evaluation to finish for all trials. Record rewards, exceptions, and timings per task.
5. **Continue.** Launch the next batch and repeat until all 12 tasks and their 36 results are complete.

**The alarm does not limit or interrupt execution.** If T is exceeded, continue checking while the job remains active and within its configured limits; do not relaunch it merely because it takes longer than estimated.

For setup errors, Runtime errors, timeouts, or insufficient resources, pause the sequence and review before continuing. Reward 0 for an incorrect solution does not by itself stop the procedure. Preserve original trials and record any repetitions without retrospectively selecting the best results.

At the end, confirm that each of the 12 tasks has three definitive results and compile a summary of successes, timings, available cost data, and incidents. Leave no pending alarms for a closed batch.
