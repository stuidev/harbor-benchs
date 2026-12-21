# Hard12 — Skiller — Completed

- **Execution:** `20261218-142422`
- **Job:** `hard12-deepseek1214-onejob-skiller-20261218-142422`
- **Agent:** Skiller 0.1.0b58
- **Model:** deepseek-flash; effort omitted, provider default
- **Dataset:** Hard12 v1.0.3
- **Harbor:** 0.27.0
- **Plan:** all 12 tasks, three independent trials each, one job, concurrency 9; agent timeout multiplier 0.4; original verifier limits. One retry per exception including timeouts; no retry solely for reward 0.
- **Results:** 36/36; 21 passed.

Independent repeat; previous executions remain unchanged. Preserve all error/retry attempts and report their usage separately.

## Current totals

36/36 valid results;21passed;usage36/36;pass@1 58.3%; pass@3 83.3%; pass-all-3 41.7%.

## Task progress

| Task | Completed results | Passed | Evidence |
|---|---:|---:|---|
| agentjido__req_llm-908 | 3/3 | 1/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| batched-eval-parity | 3/3 | 0/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| csstree-shorthand-expansion-compression | 3/3 | 3/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| happy-dom-deterministic-intersectionobserver | 3/3 | 1/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| helm-array-merge-strategies | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| jeong-sik__masc-13209 | 3/3 | 3/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| marimo-team__marimo-9754-noleak | 3/3 | 1/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| react-lead-form | 3/3 | 2/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| sqlfmt-create-table-ddl-formatting | 3/3 | 1/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| termenv-preserve-ansi-resets | 3/3 | 0/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |

## Final audit

36 valid counted results, 21 passed; pass@1 58.3%, pass@3 83.3%, pass-all-3 41.7%. Job elapsed 1:34:22; mean counted trial time 12:58. One original req_llm attempt hit AgentTimeoutError (2160 seconds); its authorized retry completed with reward 0, 16/17 functional and 385/385 regression tests. No exception on the 36 final results.

Harbor reused the trial directory and first-attempt artifacts/usage could not be recovered from surviving files or the new container database. Its usage is unavailable, NOT zero; total operational cost is unknown. The retry is included among the 36 counted results. Original timeout is traceable via local job.log and local retry-incident.txt. This preservation limitation must not be hidden.

All 36 counted usage totals match agent usage exports. Input includes cache; output includes provider completion usage.

Input 200,081,924; cache 198,027,648; output 2,138,856. Counted-result estimated cost USD 2.1855; USD 0.0607/counted attempt, excluding unavailable original timeout spend. Historical USD/M rates: 0.15 uncached input, 0.003 cached input, 0.60 output; not verified provider billing. Evidence byte-identical to surviving originals.
