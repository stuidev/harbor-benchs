# Use Harbor

Use this skill to prepare and run an evaluation with Harbor. Run commands from
the repository root. Do not select an agent, model, or benchmark on the user's behalf.

## Prepare

1. Read [use-repo] and perform [use-preflight] for the requested execution.
2. Activate `.venv/` and verify `harbor --version` (repository baseline: 0.27.0).
3. Confirm the task or dataset, agent and version, model, authentication, limits,
   trial count, concurrency, and retry policy. Ask for missing execution parameters.
4. For Skiller, follow [use-adapter-skiller]. For Hard12, consult
   [use-hard12-harbor] and follow [use-run-hard12] for a complete execution.

## Run

Inspect `harbor run --help` for the installed version. Select either a local task
with `-p PATH` or a dataset with `-d DATASET` and task filters as needed.

```bash
source .venv/bin/activate
harbor run -p TASK_PATH -a AGENT -m MODEL -k TRIAL_COUNT -n CONCURRENCY \
  --job-name UNIQUE_JOB_NAME
```

Replace placeholders and add the requested agent configuration and authentication.
Do not print secrets. Review the effective network policy: host allowlist flags
alone do not restrict access when the policy is public.

## Inspect and report

- Confirm actual job startup; accepting a request is not evidence of execution.
- Read `jobs/<job>/result.json` and each trial's result, verifier logs, and errors.
- Distinguish valid rewards from infrastructure errors and unavailable usage from zero.
- Keep warm-ups and diagnostics local. Preserve original attempts; do not silently retry.
- For long-running monitoring, follow [use-alarm].
- Use [use-template-bench], [use-template-task], and [use-template-batch] as needed.

Optionally inspect jobs with `harbor view jobs --host 127.0.0.1 --port 8090`.

## Official Harbor documentation

For additional details, consult:

- [Quick start and running evaluations](https://docs.harborframework.com/getting-started/quick-start).
- [Core concepts](https://docs.harborframework.com/core-concepts).
- [Custom and installed agents](https://docs.harborframework.com/agents/custom-agents#installed-agent).

Check the installed CLI's `--help` before using options from newer documentation.
