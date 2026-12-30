# Benchmark Hard12 — Completed

- **Execution:** `20261217-221856`
- **Job:** `hard12-deepseek1214-onejob-opencode-20261217-221856`
- **Agent:** OpenCode1.19.6;adapter.opencode.agent:OpenCodeAgent
- **Model:** deepseek/deepseek-flash;DeepSeek;1214 revision supplied by operator,API exposes alias.
- **Effort:** high explicitly requested;verified in 3 outgoing warmup payloads accepted HTTP200.
- **Configuration:** snapshots false,subagent_depth0,task deny,general/explore disabled.
- **Dataset:** Hard12v1.0.3;Harbor0.27.0.
- **Mode:** one job,36trials,concurrency9,agentx0.4,originalverifierlimits,Docker task resource limits;network public.
- **Retry:** max1 per exception including timeout,no reward0-only retry;all attempts retained.
- **Completed results:** 36/36
- **Usage accounting:** include output + separate reasoning;report spent error/retry tokens separately from counted results.

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| `termenv-preserve-ansi-resets` | 3/3 | 0/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| `agentjido__req_llm-908` | 3/3 | 2/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| `batched-eval-parity` | 3/3 | 3/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 2/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `csstree-shorthand-expansion-compression` | 3/3 | 3/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 2/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 2/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| `jeong-sik__masc-13209` | 3/3 | 3/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 2/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| `react-lead-form` | 3/3 | 0/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 2/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

## Summary

- **Passed:** 24/36 (66.7%).
- **pass@3:** 10/12; **pass-all-3:** 4/12.
- **Job wall time:** 39:04; mean total attempt time: 8:29.
- **Usage:** 36/36, including failed solutions; no error/retry attempts or additional incident usage.
- **Exceptions / timeouts / retries:** 0 / 0 / 0. No task tool calls observed.
- **Input:** 92,133,043; **cache included:** 89,982,720; **Harbor output:** 436,509; **separate reasoning:** 1,314,179; **normalized output:** 1,750,688.
- **Estimated cost:** $1.6429 total, $0.0456/attempt, using historical USD/M rates 0.15 uncached input,0.003 cached input,0.60 output including reasoning. Not verified current pricing or provider billing. Harbor recorded cost is not substituted for this estimate.
- All 36 event-stream token totals match Harbor before reasoning normalization. Original results remain unchanged; copied artifacts byte-compared with originals. Full jobs, warmup and wire-validation evidence remain local.
