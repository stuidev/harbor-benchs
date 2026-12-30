# Harbor Benchmarks

Benchmark results and reproducible evaluation procedures for coding agents using Harbor. This repository contains agent adapters, execution guides, and reports with selected trial evidence. Next we shows the most relevant benchmarks by llm models:

### DeepSeek Flash 1214 — Onejob

Hard12 v1.0.3; 36 attempts, nine concurrent trials, agent timeout ×0.4. Costs are estimates using historical rates; time includes setup and verification.

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| Claude Code — no delegation | 2.1.336 | 72.2% | 91.7% | 58.3% | 0.0548 | 8:36 | [20261217-232135](benchs/deepseek-flash-1214-onejob/claude-code/20261217-232135/bench.md) |
| Skiller | 0.1.0b61 | 69.4% | 83.3% | 50.0% | 0.0633 | 12:59 | [20261230-b61-onejob](benchs/deepseek-flash-1214-onejob/skiller/20261230-b61-onejob/bench.md) |
| OpenCode — no delegation | 1.19.6 | 66.7% | 83.3% | 33.3% | 0.0456 | 8:29 | [20261217-221856](benchs/deepseek-flash-1214-onejob/opencode/20261217-221856/bench.md) |
| Pi | 1.8.0 | 55.6% | 75.0% | 41.7% | 0.0398 | 6:18 | [20261218-004033](benchs/deepseek-flash-1214-onejob/pi/20261218-004033/bench.md) |

Skiller includes one valid passing reward after an agent timeout; Harbor did not retry it. See the [leaderboard](benchs/deepseek-flash-1214-onejob/leaderboard.md) for details.

### DeepSeek Flash — earlier executions

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| claude-code | 2.1.336 | 72.2% | 91.7% | 50.0% | 0.0700 | 14:37 | [20261204-000551](benchs/deepseek-flash/claude-code/20261204-000551/bench.md) |
| opencode | 1.19.6 | 63.9% | 83.3% | 41.7% | 0.0354 | 12:29 | [20261206-154006](benchs/deepseek-flash/opencode/20261206-154006/bench.md) |
| skiller | 0.1.0b58 | 52.8% | 75.0% | 33.3% | 0.0630 | 14:22 | [20261206-125508](benchs/deepseek-flash/skiller/20261206-125508/bench.md) |
| pi | 1.8.0 | 47.2% | 58.3% | 33.3% | 0.0502 | 11:26 | [20261203-181907](benchs/deepseek-flash/pi/20261203-181907/bench.md) |


### GPT-6.1 Sol

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| codex | 0.174.0 | 80.6% | 83.3% | 75.0% | 0.3896 | 8:45 | [20261209-054636](benchs/gpt-6.1-sol/codex/20261209-054636/bench.md) |
| skiller | 0.1.0b58 | 77.8% | 83.3% | 66.7% | 0.1677 | 7:26 | [20261208-205339](benchs/gpt-6.1-sol/skiller/20261208-205339/bench.md) |

## Running benchmarks

- [Repository guidelines](docs/use-repo.md): layout, evidence handling, and contribution rules.
- [Preflight checks](docs/use-preflight.md): verify readiness before launching.
- [Guide to running Hard12 with Harbor](docs/use-hard12-harbor.md): dataset, setup, and limits.
- [Use Harbor](docs/use-harbor.md): prepare and launch evaluations.
- [Run the full Hard12 benchmark](docs/use-run-hard12.md): batches, progress checks, and reporting.
- [Schedule an alarm](docs/use-alarm.md): notifications for long-running monitoring.

## Agents and adapters

Evaluated agents include Claude Code, OpenCode, Pi, Skiller, and Codex CLI. Exact versions and configurations are documented in the linked execution reports.

- [Bench](agents/bench/bench.yaml): benchmark operator that launches jobs, monitors progress, and maintains reports.
- [Alarm](agents/alarm/alarm.yaml): delayed notifications to resume Bench.
- [Skiller adapter](adapter/skiller/) and [execution guide](docs/use-adapter-skiller.md).
- [OpenCode adapter](adapter/opencode/).
- [Pi adapter](adapter/pi/).

Claude Code and Codex CLI use Harbor's built-in integrations in the reported executions.
