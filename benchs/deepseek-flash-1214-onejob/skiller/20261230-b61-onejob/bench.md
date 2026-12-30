# Hard12 — Completed

Execution `20261230-b61-onejob`; Hard12 v1.0.3; Harbor 0.27.0; Skiller 0.1.0b61; deepseek-flash, effort omitted/provider default.
Job `hard12-deepseek1214-onejob-skiller-20261230-b61-onejob`; k3 n9; agent timeout x0.4; original verifiers; one retry per exception including timeout, not solely reward0. Standard artifacts only.

| Task | Completed results | Passed | Evidence |
|---|---:|---:|---|
| **Single-job batch** | | | |
| agentjido__req_llm-908 | 3/3 | 0/3 | [Task](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| batched-eval-parity | 3/3 | 3/3 | [Task](tasks/batched-eval-parity/batched-eval-parity.md) |
| claude-code-by-agents-recursive-delegation | 3/3 | 2/3 | [Task](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| csstree-shorthand-expansion-compression | 3/3 | 3/3 | [Task](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| happy-dom-deterministic-intersectionobserver | 3/3 | 3/3 | [Task](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| helm-array-merge-strategies | 3/3 | 3/3 | [Task](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | [Task](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| jeong-sik__masc-13209 | 3/3 | 3/3 | [Task](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| marimo-team__marimo-9754-noleak | 3/3 | 2/3 | [Task](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| react-lead-form | 3/3 | 1/3 | [Task](tasks/react-lead-form/react-lead-form.md) |
| sqlfmt-create-table-ddl-formatting | 3/3 | 2/3 | [Task](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| termenv-preserve-ansi-resets | 3/3 | 0/3 | [Task](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |

Completed: 36/36; passed: 25/36. Usage exports verified: 36/36. Retry originals remain local; any superseded spend will be reported separately.

## Summary and incident

25/36 passed (69.4%); pass@3 83.3%; pass-all-3 50.0%. Mean total time 12:59. Estimated cost $2.2802 total, $0.0633 per attempt at historical rates, not verified billing. Usage exports matched Harbor for all 36 attempts.

MASC trial `jeong-sik__masc-13209__5J3ziEe` reached the 2160-second agent timeout. Harbor recorded `AgentTimeoutError`, graded the attempt and reported valid reward 1 (28/28 functional, 4/4 regression); its policy was `should_retry: false`, so it was not retried despite the planned retry on exceptions. Interrupt was enqueued. No other exceptions or retries were recorded. Full jobs remain local.
