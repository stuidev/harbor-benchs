# Run the full Hard12 benchmark

Evaluate all 12 Hard12 tasks with three independent trials per task: **36 completed results**. You operate the benchmark: launch jobs, check progress, and record results using the report formats referenced below.

## Benchmark parameters

Before starting, confirm:

- Agent or adapter, version, model, and required configuration and credentials.
- Hard12 version, three trials per task, batch plan, concurrency, limits, and retry policy.
- Execution ID and your own Bench run ID for alarms.

Complete the checks in [Use this repository]. Ask for missing parameters and keep the selected configuration unchanged throughout the execution.

Verify alarm delivery as described in [Schedule an alarm]. If setup or authentication is uncertain, run a separate warm-up and exclude it from the benchmark results.

## Plan execution in batches

Select one of the plans below or agree on another grouping that fits the machine. Run three independent trials per task. Start the next batch only after all solution work and verification in the current batch finish.

The estimates below use Skiller with DeepSeek V4.1 Flash 1017 and the limits in the [Guide to running Hard12 with Harbor]. They assume task images are available and exclude image downloads. They are planning estimates, not execution deadlines.

### One task × 3 trials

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

### Two tasks × 3 trials: 6 trials per batch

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

## Execution files

Keep each execution separate under `benchs/<agent>/<execution-id>/`, where `<agent>` identifies the evaluated agent, not Bench. Use the same execution ID in reports and job names.

```text
benchs/<agent>/<execution-id>/
  bench.md                         Full batch plan and current benchmark results.
  inprogress.md                    Short, timestamped execution updates.
  tasks/
    <task-id>/
      <task-id>.md                 Task report with all trials and their usage.
      trials/
        <trial-id>/
          result.json              Original trial result.
          verifier/                Verifier rewards and logs.
          exception.txt            Only if an error occurred.
```

Add task reports as execution advances. Copy the selected Harbor artifacts into each task's `trials/` directory, preserving their contents and including errors and replacements. Do not copy the job summary into task directories; it may include other tasks. Record the original job ID in each task report for traceability. Keep full jobs locally; do not copy all job artifacts into the report directory. Review selected files for sensitive data before committing them. Do not overwrite previous executions or original trial evidence.

## Start the benchmark

1. Create the execution directory and `bench.md` using the [Benchmark report example]. Record the complete plan, including every batch and task. Leave result and evidence cells blank for tasks that have not started.
2. Create `inprogress.md`. Record the execution ID, start time, selected configuration, preflight outcome, and any separate warm-up evidence.
3. Launch the first batch. Follow the plan batch by batch, updating these files as results become available.

Use the examples as formats, not as results to copy: replace their identifiers, configuration, counts, and evidence with your execution's verified data. Adjust relative links to the report's location.

## Execute a batch

1. **Check and launch.** Check CPU, available RAM, and free disk before each batch, allowing for overlapping verifiers. Select only the planned tasks and launch the Harbor job or jobs. Record job IDs, task selection, and start time in `inprogress.md`; add available evidence links to `bench.md`.
2. **Schedule an alarm.** Let T be the estimated batch duration; for paired tasks, use the longer estimate. Schedule a check in T/3 (for example, 8 minutes for T = 24 minutes). Record the returned alarm run ID and next check time. Return to input wait so the alarm can resume you. Stating an intention does not schedule a check.
3. **Record each check briefly.** When notified, inspect trial results, exceptions, active work, and resources. Append a short timestamped entry to `inprogress.md`: batch, completed/planned results, passed count, incidents, and next action. Update partial counts in `bench.md`. If work continues without incidents, schedule another check in T/3 and record its alarm ID.
4. **Report completed tasks.** When a task's trials finish, create or update `tasks/<task-id>/<task-id>.md` using the [Task report example], including the usage table. Show every attempt, including setup errors and replacements. Update that task's row in `bench.md` immediately; do not wait for the other tasks in the batch. If a task is blocked, report its available results and leave its status incomplete.
5. **Close the batch.** Once all trials and verifiers finish, update the batch section in `bench.md` and link its task reports. Append a short closure entry to `inprogress.md`. Leave no pending alarms for the closed batch.
6. **Continue or pause.** Start the next batch only if the current batch has its required results and there are no unresolved incidents. Repeat until all 12 tasks have three valid completed results.

The alarm does not limit or interrupt execution. If T is exceeded, continue checking while jobs remain active and within their configured limits; do not relaunch them merely because they take longer than estimated.

For installation errors, Runtime errors, timeouts, or insufficient resources, pause new launches and review before continuing. Continue monitoring any active work. Reward 0 for an incorrect solution does not by itself stop the procedure. Do not silently repeat trials: record the reason and authorization for replacements, preserve original attempts, and never select the best rewards retrospectively.

Count completed trials with valid rewards of either 0 or 1 toward the required total. Installation failures and other errors without a valid result remain visible but do not count as completed results or as reward 0.

## Present results

Use `bench.md` as the entry point for the execution's results. Keep it current during execution and mark it Completed only after verifying that all 12 tasks have three valid completed results. Present the total passed out of 36, the percentage, batch and task outcomes, and incidents or authorized replacements. Summarize available timing and usage data from the task reports; distinguish unavailable cost from zero and recorded estimates from verified provider billing.

Link `bench.md` directly to each `tasks/<task-id>/<task-id>.md` report. Link each trial row in the task report to its copied `trials/<trial-id>/result.json` and relevant verifier or exception files. Keep the original job and trial IDs in the reports so the full local artifacts remain traceable.

Use `inprogress.md` for timestamped progress and decisions. Link incident reports in `issues/<agent>/` when applicable. Finish with no pending alarms. If you cannot complete the execution, mark it Paused and state the missing results and required next action instead of presenting it as complete.
