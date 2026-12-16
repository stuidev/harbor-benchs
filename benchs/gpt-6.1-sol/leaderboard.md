# Hard12 — GPT-6.1 Sol

- **Dataset:** Hard12 **v1.0.3**
- **Harbor:** **0.27.0**
- **Selected model:** `gpt-6.1-sol` / `openai/gpt-6.1-sol`
- **Provider:** Codex
- **Reasoning effort:** medium (Skiller default, confirmed by operator; Codex explicit)
- **Agent timeout multiplier:** ×0.25 for all executions
- **Configuration:** effective identifiers and configurations are documented in each execution report.

## Per-harness results

Each harness was evaluated on the same 12 Hard12 tasks, with three independent attempts per task, for a total of 36 counted results per execution. The table below summarizes performance, cost, and time, sorted by pass@1 in descending order. Warm-ups, partial experiments, and diagnostics are excluded.

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| codex | 0.174.0 | 80.6% | 83.3% | 75.0% | 0.3896 | 8:45 | [20261209-054636](codex/20261209-054636/bench.md) |
| skiller | 0.1.0b58 | 77.8% | 83.3% | 66.7% | 0.1677 | 7:26 | [20261208-205339](skiller/20261208-205339/bench.md) |
| opencode (no subagents) | 1.19.6 | 61.1% | 83.3% | 50.0% | 0.3162 | 11:32 | [20261215-235445](opencode/20261215-235445/bench.md) |

OpenCode disables delegation and snapshots. Two earlier full Helm/HappyDOM batches were excluded by user authorization after provider quota incidents; all original attempts remain local. The second full replacement is counted. Codex session audit found one session per counted attempt and no delegation calls; Harbor usage matches session totals in all 36 attempts.

### Definitions

- **pass@1:** mean per-task pass rate (equivalent to passed trials/36 with three trials per task).
- **pass@3:** fraction of the 12 tasks with at least one passing trial out of three.
- **pass-all-3:** fraction of the 12 tasks with all three trials passing.
- **$/task:** see [Token usage by harness](#token-usage-by-harness).
- **Time/task:** mean total duration per attempt (`finished_at − started_at`), in min:sec; includes setup, agent execution, and verification.
- **Execution:** link to the execution report and supporting evidence.

Pass metrics use the 36 counted results, including accepted replacements; attempts without a valid reward are excluded.

## Token usage by harness

Token counts come from Harbor trial results (`agent_result`). Total cost is estimated at uniform rates of **$2.00 input / $0.10 cache / $10.00 output per 1M tokens**, matching the recorded Codex cost calculation, not verified billing or subscription charges. The formula used is shown below the table.

| Harness | Input | Cache | Cache hit % | Output | $/task |
|---|---:|---:|---:|---:|---:|
| codex (0.174.0) | 48,375,663 | 46,304,768 | 95.72% | 525,236 | 0.3896 |
| skiller (0.1.0b58) | 9,314,705 | 7,965,952 | 85.52% | 254,379 | 0.1677 |
| opencode (1.19.6, no subagents) | 39,975,692 | 38,105,011 | 95.32% | 383,027 | 0.3162 |

### Definitions

- **Input:** total input tokens, including Cache; do not add them together.
- **Cache:** input tokens served from cache.
- **Cache hit %:** cached input tokens as a percentage of Input; higher means greater cache reuse.
- **Output:** total generated tokens.
- **$/task:** estimated total cost divided by attempts with usage data, using the formula below.


```text
Cache hit % = Cache / Input × 100
Cost = ((Input − Cache) × 2.00 + Cache × 0.10 + Output × 10.00) / 1,000,000
$/task = Cost / attempts with usage data
```

## Per-task results

| Hard12 task id | Codex | Skiller  OpenCode (no subagents) |
|---|---:|---:---:|
| agentjido__req_llm-908 | 0/3 | 0/3  0/3 |
| batched-eval-parity | 3/3 | 3/3  3/3 |
| claude-code-by-agents-recursive-delegation | 3/3 | 3/3  1/3 |
| csstree-shorthand-expansion-compression | 3/3 | 3/3  1/3 |
| happy-dom-deterministic-intersectionobserver | 3/3 | 3/3  1/3 |
| helm-array-merge-strategies | 2/3 | 2/3  1/3 |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3  3/3 |
| jeong-sik__masc-13209 | 3/3 | 3/3  3/3 |
| marimo-team__marimo-9754-noleak | 3/3 | 3/3  3/3 |
| react-lead-form | 3/3 | 3/3  3/3 |
| sqlfmt-create-table-ddl-formatting | 3/3 | 2/3  3/3 |
| termenv-preserve-ansi-resets | 0/3 | 0/3  0/3 |

## Published reference

[Codex medium — published reference](https://ibragim.dev/leaderboard-v2/): pass@1 **77.8%**, pass@3 **83.3%**, pass-all-3 **66.7%**, Time/task **6:54**, $/task **0.51**. Timing scope and configuration comparability are not established; reference figures are not included in the tables above.
