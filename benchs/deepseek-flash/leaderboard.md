# Hard12 — DeepSeek Flash

> **Skiller update:** Results use execution `20261210-210458` with the updated system prompt and complete token usage for all 36 counted attempts. The three MASC trials were replaced with user authorization to address operational incidents, not to improve the score. Original attempts are preserved in the execution report.

- **Dataset:** Hard12 **v1.0.3**
- **Harbor:** **0.27.0**
- **Selected model:** `deepseek-flash` / `deepseek/deepseek-flash`
- **Provider:** DeepSeek
- **Agent timeout multiplier:** ×0.25 for all executions
- **Configuration:** effective identifiers and configurations are documented in each execution report.

## Per-harness results

Each harness was evaluated on the same 12 Hard12 tasks, with three independent attempts per task, for a total of 36 counted results per execution. The table below summarizes performance, cost, and time, sorted by pass@1 in descending order. Warm-ups, partial experiments, and diagnostics are excluded.

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| claude-code | 2.1.336 | 72.2% | 91.7% | 50.0% | 0.0700 | 14:37 | [20261204-000551](claude-code/20261204-000551/bench.md) |
| opencode | 1.19.6 | 63.9% | 83.3% | 41.7% | 0.0354 | 12:29 | [20261206-154006](opencode/20261206-154006/bench.md) |
| skiller | 0.1.0b58 | 58.3% | 91.7% | 25.0% | 0.0680 | 14:59 | [20261210-210458](skiller/20261210-210458/bench.md) |
| pi | 1.8.0 | 47.2% | 58.3% | 33.3% | 0.0502 | 11:26 | [20261203-181907](pi/20261203-181907/bench.md) |

### Definitions

- **pass@1:** mean per-task pass rate (equivalent to passed trials/36 with three trials per task).
- **pass@3:** fraction of the 12 tasks with at least one passing trial out of three.
- **pass-all-3:** fraction of the 12 tasks with all three trials passing.
- **$/task:** see [Token usage by harness](#token-usage-by-harness).
- **Time/task:** mean total duration per attempt (`finished_at − started_at`), in min:sec; includes setup, agent execution, and verification.
- **Execution:** link to the execution report and supporting evidence.

Pass metrics use the 36 counted results, including accepted replacements; attempts without a valid reward are excluded. Zeros from blocked verifiers are retained.

## Token usage by harness

Token counts come from Harbor trial results (`agent_result`). Total cost is estimated using [DeepSeek Flash off-peak rates](https://api-docs.deepseek.com/quick_start/pricing.md). The formula used is shown below the table.

| Harness | Input | Cache | Cache hit % | Output | $/task |
|---|---:|---:|---:|---:|---:|
| claude-code (2.1.336) | 225,743,721 | 223,209,728 | 98.88% | 2,450,305 | 0.0700 |
| opencode (1.19.6) | 178,226,704 | 175,714,304 | 98.59% | 617,583 | 0.0354 |
| skiller (0.1.0b58) | 224,364,283 | 222,223,616 | 99.05% | 2,436,429 | 0.0680 |
| pi (1.8.0) | 137,122,565 | 134,683,766 | 98.22% | 1,730,882 | 0.0502 |

### Definitions

- **Input:** total input tokens, including Cache; do not add them together.
- **Cache:** input tokens served from cache.
- **Cache hit %:** cached input tokens as a percentage of Input; higher means greater cache reuse.
- **Output:** total generated tokens.
- **$/task:** estimated total cost divided by attempts with usage data, using the formula below.


```text
Cache hit % = Cache / Input × 100
Cost = ((Input − Cache) × 0.15 + Cache × 0.003 + Output × 0.60) / 1,000,000
$/task = Cost / attempts with usage data
```

## Per-task results

| Hard12 task id | Skiller | Pi | Claude Code | OpenCode |
|---|---:|---:|---:|---:|
| agentjido__req_llm-908 | 0/3 | 0/3 | 0/3 | 0/3 |
| batched-eval-parity | 1/3 | 0/3 | 2/3 | 2/3 |
| claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | 3/3 | 3/3 |
| csstree-shorthand-expansion-compression | 1/3 | 2/3 | 3/3 | 3/3 |
| happy-dom-deterministic-intersectionobserver | 3/3 | 3/3 | 3/3 | 3/3 |
| helm-array-merge-strategies | 2/3 | 3/3 | 3/3 | 3/3 |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 0/3 | 2/3 | 1/3 |
| jeong-sik__masc-13209 | 2/3 | 2/3 | 3/3 | 2/3 |
| marimo-team__marimo-9754-noleak | 1/3 | 1/3 | 1/3 | 1/3 |
| react-lead-form | 2/3 | 0/3 | 2/3 | 3/3 |
| sqlfmt-create-table-ddl-formatting | 2/3 | 3/3 | 3/3 | 2/3 |
| termenv-preserve-ansi-resets | 1/3 | 0/3 | 1/3 | 0/3 |
