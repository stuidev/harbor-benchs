# Use this repository

## Repository layout

```text
adapter/             Harbor adapters and model/provider resolution.
agents/
  alarm/             Delayed notifications to your Bench run.
  bench/             Benchmark operator.
harness/sk-harbor/   Skiller evaluation flow, instructions, profile, and providers.
benchs/              Benchmark reports and selected evidence, grouped by model, evaluated agent, and execution.
docs/                Execution guides and report formats.
issues/              Incident reports and supporting evidence.
scripts/             Evaluation launchers.
tests/               Adapter and agent configuration tests.
todo/                Planned improvements.

Local, ignored directories:
.venv/               Harbor Python environment.
python/              Downloaded Python runtimes.
datasets/hard12/      Downloaded Hard12 tasks.
dist/                Downloaded Skiller wheels.
jobs/                Full original Harbor jobs.
logs/                Launcher logs, work directory
diagnostics/         Local diagnostic artifacts.
```

Keep downloaded data, environments, full jobs, and credentials out of Git. Ignoring a path does not untrack files already committed; do not delete or rewrite historical evidence as part of a benchmark run.

## Local tests and warm-ups

Exploratory test runs, smoke tests, warm-ups, and diagnostics—including their reports, results, logs, and evidence—must remain local by default, preferably under ignored `logs/` or `diagnostics/` directories, with full jobs in `jobs/`. Do not stage (add to the Git index), commit, push, or include these artifacts in a pull request unless the user explicitly authorizes adding them to the repository. Permission to run a test or warm-up, or to publish benchmark results, does not authorize publishing these local artifacts. This rule concerns execution artifacts, not unit-test source code under `tests/`. Do not remove previously committed historical evidence without explicit authorization.

## Benchmark files

Only complete Hard12 benchmark executions belong under `benchs/`. Organize by model, evaluated agent, and execution; maintain `benchs/<model>/leaderboard.md` for comparisons, following [Leaderboard report template]. Keep partial experiments, warm-ups, and diagnostics local. Preserve failed benchmark attempts and authorized replacements within their complete execution for traceability.

Keep each execution separate:

```text
benchs/<model>/<agent>/<execution-id>/
  bench.md
  tasks/
    <task-id>/
      <task-id>.md
      trials/
        <trial-id>/
          result.json
          verifier/
          exception.txt       Only if an error occurred.
```

Copy only the selected per-task artifacts described in [Run the full Hard12 benchmark]. Keep the full originals in local `jobs/`; do not copy job summaries into task directories. Selected verifier logs under this report structure are allowed by `.gitignore`, despite the general `*.log` exclusion. Review every selected artifact for sensitive data before committing it.

## Execution guides

- [Guide to running Hard12 with Harbor]: dataset, limits, and built-in-agent execution.
- [Use Harbor]: Skiller installation and configuration.
- [Run the full Hard12 benchmark]: batches, progress checks, and results.
- [Schedule an alarm]: notifications to resume your own Bench run.

- [Check documentation]: report consistency, evidence, and guide references.

## Preflight checks

Before launching a benchmark, complete [Preflight checks] and record the outcome in the execution's `inprogress.md`.

# Repo Contributions

- Do not create commits, push changes, or open pull requests without explicit user approval for the corresponding action. A request to implement, update, or migrate files is not approval for Git publication actions.
- to new benchs ask to work in a new branch, name it `bench/<execution-id>`.
- Commit only files relevant to the execution: reports, selected trial evidence, and related incident reports. Keep unrelated user changes out of your commits.
- Do not commit full jobs, inprogress.md files, downloaded tasks, wheels, environments, credentials, or launcher logs. Do not force-add ignored artifacts to bypass this policy.
