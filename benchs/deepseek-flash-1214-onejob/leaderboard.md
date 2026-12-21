# Hard12 — DeepSeek Flash 1214 — One job

- **Dataset:** Hard12 **v1.0.3**
- **Harbor:** **0.27.0**
- **Selected model:** `deepseek-flash` / `deepseek/deepseek-flash`
- **Provider:** DeepSeek
- **Agent timeout multiplier:** 0.4; original verifier limits.
- **Configuration:** one job, concurrency 9, three independent attempts per task, one exception retry allowed (none used). Effective settings in execution report.
- **Revision:** 1214 is operator-supplied; API exposes the alias, not a verified revision.

## Per-harness results

All 12 tasks have three counted results each. Warm-ups and diagnostics are excluded. This configuration is separate from the [four-job x0.3 benchmark](../deepseek-flash-1214/leaderboard.md); differences cannot be attributed solely to job grouping.

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| Claude Code — no delegation | 2.1.336 | 72.2% | 91.7% | 58.3% | 0.0548 | 8:36 | [20261217-232135](claude-code/20261217-232135/bench.md) |
| OpenCode — no delegation | 1.19.6 | 66.7% | 83.3% | 33.3% | 0.0456 | 8:29 | [20261217-221856](opencode/20261217-221856/bench.md) |
| Skiller | 0.1.0b58 | 63.9% | 91.7% | 25.0% | 0.0574 | 12:32 | [20261217-151527](skiller/20261217-151527/bench.md) |
| Pi | 1.8.0 | 55.6% | 75.0% | 41.7% | 0.0398 | 6:18 | [20261218-004033](pi/20261218-004033/bench.md) |
| Skiller — repeat | 0.1.0b58 | 58.3% | 83.3% | 41.7% | 0.0607† | 12:58 | [20261218-142422](skiller/20261218-142422/bench.md) |
| Skiller — concurrency 6 | 0.1.0b58 | 61.1% | 91.7% | 16.7% | 0.0611‡ | 13:14 | [20261218-182313](skiller/20261218-182313/bench.md) |

### Definitions

- **pass@1:** passing attempts / 36.
- **pass@3:** tasks with at least one passing attempt / 12.
- **pass-all-3:** tasks with three passing attempts / 12.
- **$/task:** estimated USD per attempt with usage, not per group of three.
- **Time/task:** mean finished_at minus started_at across counted attempts, including setup and verification.
- **Execution:** execution report and selected evidence.

## Token usage by harness

Usage is available for 36/36 attempts per harness, including reward 0. No error or retry attempts occurred in the initial four executions. The Skiller repeat had one timed-out original attempt with unavailable usage. Input includes Cache; provider completion_tokens includes generated reasoning, not added twice. Costs use historical [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing.md) rates for comparability, not verified current tariffs or billing.

| Harness | Input | Cache | Cache hit % | Output | $/task |
|---|---:|---:|---:|---:|---:|---:|
| Skiller (0.1.0b58) | 177,985,239 | 176,024,320 | 98.90% | 2,072,789 | 0.0574 |
| OpenCode (1.19.6) | 92,133,043 | 89,982,720 | 97.67% | 1,750,688 | 0.0456 |
| Claude Code (2.1.336) | 111,109,950 | 108,775,040 | 97.90% | 2,162,960 | 0.0548 |
| Pi (1.8.0) | 73,734,737 | 71,354,737 | 96.77% | 1,437,414 | 0.0398 |
| Skiller repeat (0.1.0b58) | 200,081,924 | 198,027,648 | 98.97% | 2,138,856 | 0.0607† |
| Skiller n6 (0.1.0b58) | 186,794,060 | 184,842,752 | 98.96% | 2,253,071 | 0.0611‡ |

### Definitions

- **Input:** total input including cached input.
- **Cache:** cached input tokens.
- **Output:** generated tokens; OpenCode normalized by adding separate reasoning to Harbor output.
- **$/task:** estimated total cost divided by 36 attempts with usage.

```text
Cache hit % = Cache / Input × 100
Cost = ((Input − Cache) × 0.15 + Cache × 0.003 + Output × 0.60) / 1,000,000
$/task = Cost / attempts with usage data
```

## Configuration and accounting

Skiller omits effort, using DeepSeek documented high default. OpenCode explicitly requests high; three warmup payloads were verified accepted HTTP200. OpenCode delegation and snapshots disabled. Its raw output excludes separate reasoning; normalized output adds both. All 36 event-stream totals match Harbor before normalization. Full original jobs and validation diagnostics remain local. Claude Code explicitly requests high; two warmup HTTP200 payloads verified output_config.effort high. Task, Agent and team tools blocked; no delegation calls observed. All 36 session-result usage totals match Harbor. Reasoning included in output. Harbor recorded costs are not used as DeepSeek billing. No timeouts, errors or retries in the initial four executions; the repeat below had one timeout and one retry.

Pi explicitly requests high, context window 1,000,000, using openai-completions with no extensions/MCP added. All 36 session usage totals match Harbor; reasoning is included in output. No exceptions, timeouts or retries.

† Skiller repeat cost covers the 36 counted results, including the successful execution of the retry (reward 0), but excludes unavailable consumption of the first timed-out req_llm attempt. Operational total cost is unknown. Both independent Skiller executions are retained; no best-of selection. Repeat had one timeout and one authorized retry; original trial files were overwritten by Harbor directory reuse. See execution report for the preservation limitation.

‡ Skiller concurrency-6 execution retains the same x0.4 limits, version and profile; it had one MASC timeout and one authorized retry. Table usage/cost covers 36 counted results. Additional original-attempt cost USD 0.017669; operational total USD 2.216736. Original evidence and usage were preserved before Harbor retry deletion. Previous executions remain independent.

## Per-task results

| Hard12 task id | Skiller | OpenCode | Claude Code | Pi | Skiller repeat | Skiller n6 |
|---|---:|---:|---:|---:|---:|---:|
| datacurve/termenv-preserve-ansi-resets | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 1/3 |
| ibragim-badertdinov/agentjido__req_llm-908 | 2/3 | 2/3 | 1/3 | 3/3 | 1/3 | 0/3 |
| ibragim-badertdinov/batched-eval-parity | 2/3 | 3/3 | 3/3 | 1/3 | 0/3 | 2/3 |
| ibragim-badertdinov/claude-code-by-agents-recursive-delegation | 2/3 | 2/3 | 3/3 | 1/3 | 3/3 | 2/3 |
| ibragim-badertdinov/csstree-shorthand-expansion-compression | 2/3 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 |
| ibragim-badertdinov/happy-dom-deterministic-intersectionobserver | 3/3 | 2/3 | 3/3 | 1/3 | 1/3 | 3/3 |
| ibragim-badertdinov/helm-array-merge-strategies | 2/3 | 3/3 | 3/3 | 2/3 | 3/3 | 3/3 |
| ibragim-badertdinov/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 2/3 | 2/3 | 1/3 | 3/3 | 3/3 | 2/3 |
| ibragim-badertdinov/jeong-sik__masc-13209 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 |
| ibragim-badertdinov/marimo-team__marimo-9754-noleak | 1/3 | 2/3 | 1/3 | 3/3 | 1/3 | 2/3 |
| ibragim-badertdinov/react-lead-form | 1/3 | 0/3 | 3/3 | 0/3 | 2/3 | 1/3 |
| ibragim-badertdinov/sqlfmt-create-table-ddl-formatting | 3/3 | 2/3 | 2/3 | 0/3 | 1/3 | 2/3 |
