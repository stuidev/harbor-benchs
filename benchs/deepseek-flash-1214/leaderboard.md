# Hard12 — DeepSeek Flash 1214

- **Dataset:** Hard12 **v1.0.3**
- **Harbor:** **0.27.0**
- **Selected model:** `deepseek-flash` / `deepseek/deepseek-flash`
- **Provider:** DeepSeek
- **Agent timeout multiplier:** **0.3** for all executions; original verifier limits.
- **Revision:** 1214 is the operator-supplied revision; the API exposes the alias, not an independently verified revision identifier.
- **Configuration:** separate harness executions; batches of 4 + 4 + 2 + 2 tasks, three independent attempts per task, maximum concurrency 12. No automatic retries. Effective network policy is public.

## Per-harness results

Each harness has 36 counted results over the same 12 tasks. Warm-ups and diagnostics are excluded. Results are sorted by pass@1.

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| claude-code | 2.1.336 | 77.8% | 91.7% | 50.0% | 0.0553 | 9:46 | [20261216-212813](claude-code/20261216-212813/bench.md) |
| opencode | 1.19.6 | 75.0% | 91.7% | 66.7% | 0.0476 | 9:12 | [20261216-225153](opencode/20261216-225153/bench.md) |
| skiller | 0.1.0b58 | 69.4% | 91.7% | 50.0% | 0.0596 | 13:45 | [20261216-150217](skiller/20261216-150217/bench.md) |
| pi | 1.8.0 | 55.6% | 83.3% | 16.7% | 0.0408 | 6:46 | [20261217-004614](pi/20261217-004614/bench.md) |

### Definitions

- **pass@1:** mean per-task pass rate, equivalent to passing trials / 36.
- **pass@3:** fraction of tasks with at least one passing trial.
- **pass-all-3:** fraction of tasks with three passing trials.
- **$/task:** estimated USD per attempt with usage data, not per three-attempt task batch; see below.
- **Time/task:** mean `finished_at − started_at`, including setup, agent execution, cleanup and verification.
- **Execution:** execution report linking all task reports and selected evidence.

## Token usage by harness

All four executions have usage for 36/36 counted attempts. Input includes Cache; do not add them. Costs use the same historical [DeepSeek Flash off-peak rates](https://api-docs.deepseek.com/quick_start/pricing.md) as the prior leaderboard for comparability, not verified current 1214 tariffs or provider billing.

| Harness | Input | Cache | Cache hit % | Output | $/task |
|---|---:|---:|---:|---:|---:|
| claude-code (2.1.336) | 121,338,475 | 119,068,032 | 98.13% | 2,152,169 | 0.0553 |
| opencode (1.19.6) | 97,832,414 | 95,686,400 | 97.81% | 1,842,402 | 0.0476 |
| skiller (0.1.0b58) | 184,394,793 | 182,416,256 | 98.93% | 2,171,257 | 0.0596 |
| pi (1.8.0) | 70,347,415 | 68,156,662 | 96.89% | 1,561,672 | 0.0408 |

### Definitions

- **Output:** normalized generated tokens including reasoning.
- **Cache hit %:** Cache / Input × 100.
- **$/task:** estimated total cost / 36 attempts with usage data.

```text
Cache hit % = Cache / Input × 100
Cost = ((Input − Cache) × 0.15 + Cache × 0.003 + Output × 0.60) / 1,000,000
$/task = Cost / attempts with usage data
```

### Accounting audit

- **OpenCode:** Harbor reports 459,220 output tokens but omits 1,383,182 separate reasoning tokens. Normalized output is 1,842,402. Estimated cost is **$0.0476/attempt**, correcting the previously communicated $0.0246. Raw results are preserved unchanged. All 36 SQLite totals match Harbor before normalization; 36 sessions, zero children and no `task` calls were found.
- **Claude Code:** all 36 session-result totals match Harbor. Thinking tokens are a subset of output and are not added again.
- **Pi:** all 36 session sums match Harbor; each usage record satisfies totalTokens = input + cacheRead + cacheWrite + output. Reasoning is a subset of output.
- **Skiller:** all 36 usage export sums match Harbor; its provider mapper uses completion_tokens for output. No extra reasoning count is added.
- These checks establish consistency with saved client/provider usage, not independently verified billing.

## Configuration and incidents

- **Claude Code:** effort high requested; internal effort not independently verified. Delegation blocked through Task, Agent and team-tool exclusions.
- **OpenCode:** native reasoning default, no explicit effort; snapshot false, subagent depth 0, task denied, general/explore disabled. Its reasoning configuration is not identical to the other harnesses.
- **Pi:** high reasoning, 1,000,000 context, openai-completions API; no extensions or MCP added.
- **Skiller:** pinned 0.1.0b58 harness configuration. Three agent timeouts: two MASC attempts passed all verifier tests; one req_llm attempt received reward 0. All retain valid rewards and usage. MASC experienced compilation delays, memory/swap pressure and one cleanup timeout.
- **Pi replacement:** one Marimo attempt failed during NVM Node 22 installation before agent execution, without reward or usage. The user authorized exactly one replacement, which passed. Both attempts remain in its task report; only the replacement enters the 36 counted results.
- Earlier warm-ups and installation diagnostics remain local and are excluded from publication.
- Historical model runs used multiplier 0.25, so differences versus those runs cannot be attributed solely to model revision. Historical OpenCode costs have not been normalized here and must not be compared directly.

## Per-task results

| Hard12 task id | Claude Code | OpenCode | Skiller | Pi |
|---|---:|---:|---:|---:|
| datacurve/termenv-preserve-ansi-resets | 0/3 | 0/3 | 1/3 | 0/3 |
| ibragim-badertdinov/agentjido__req_llm-908 | 2/3 | 1/3 | 1/3 | 2/3 |
| ibragim-badertdinov/batched-eval-parity | 2/3 | 3/3 | 3/3 | 1/3 |
| ibragim-badertdinov/claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | 3/3 | 2/3 |
| ibragim-badertdinov/csstree-shorthand-expansion-compression | 3/3 | 3/3 | 3/3 | 2/3 |
| ibragim-badertdinov/happy-dom-deterministic-intersectionobserver | 2/3 | 3/3 | 3/3 | 2/3 |
| ibragim-badertdinov/helm-array-merge-strategies | 3/3 | 3/3 | 3/3 | 2/3 |
| ibragim-badertdinov/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | 2/3 | 3/3 |
| ibragim-badertdinov/jeong-sik__masc-13209 | 3/3 | 3/3 | 3/3 | 3/3 |
| ibragim-badertdinov/marimo-team__marimo-9754-noleak | 2/3 | 1/3 | 0/3 | 2/3 |
| ibragim-badertdinov/react-lead-form | 2/3 | 1/3 | 1/3 | 0/3 |
| ibragim-badertdinov/sqlfmt-create-table-ddl-formatting | 3/3 | 3/3 | 2/3 | 1/3 |
