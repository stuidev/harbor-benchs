# Hard12 — Skiller n6 — Completed

- **Execution:** `20261218-182313`
- **Job:** `hard12-deepseek1214-onejob-skiller-n6-20261218-182313`
- **Dataset:** Hard12 v1.0.3
- **Harbor:** 0.27.0
- **Agent:** Skiller 0.1.0b58
- **Model:** deepseek-flash; effort omitted (provider default)
- **Plan:** all 12 tasks, three independent trials each, one job, concurrency 6; agent timeout multiplier 0.4; original verifier limits. One retry per exception including timeouts; no retry solely for reward 0.
- **Results:** 36/36; 22 passed.

Independent execution; previous benchmarks remain unchanged. A local launcher copies original trial directories before Harbor retry deletion; no agent or task changes. Failed/retried consumption reported separately.

## Current totals

36/36 valid results;22passed;usage36/36;pass@1 61.1%; pass@3 91.7%; pass-all-3 16.7%.

## Task progress

| Task | Completed results | Passed | Evidence |
|---|---:|---:|---|
| agentjido__req_llm-908 | 3/3 | 0/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| batched-eval-parity | 3/3 | 2/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| claude-code-by-agents-recursive-delegation | 3/3 | 2/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| csstree-shorthand-expansion-compression | 3/3 | 2/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| happy-dom-deterministic-intersectionobserver | 3/3 | 3/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| helm-array-merge-strategies | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 2/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| jeong-sik__masc-13209 | 3/3 | 2/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| marimo-team__marimo-9754-noleak | 3/3 | 2/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| react-lead-form | 3/3 | 1/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| sqlfmt-create-table-ddl-formatting | 3/3 | 2/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| termenv-preserve-ansi-resets | 3/3 | 1/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |

## Final audit

36 counted results;22passed. pass@1 61.1%,pass@3 91.7%,pass-all-3 16.7%. One original MASC timeout and one authorized retry; final result exceptions: []. Original failed attempt preserved locally with selected evidence linked in task report.

Job elapsed1:39:28; mean counted trial duration 13:14. Counted input186,794,060/cache184,842,752/output2,253,071, verified against exports36/36. Input includes cache; output includes completion reasoning. Counted cost USD 2.199067; USD 0.0611/counted attempt. Original retry overhead USD 0.017669; operational total USD 2.216736. Historical rates USD/M 0.15 uncached input,0.003 cached input,0.60 output; not verified provider billing.
