# Hard12 — Completed

- Execution: 20261216-150217
- Harbor0.27.0; Hard12 v1.0.3; Skiller0.1.0b58.
- DeepSeek alias `deepseek-flash`; revision1214 supplied by operator, not independently exposed by API.
- Agent timeout x0.3; original verifiers; task CPU/memory limits. No automatic retries.
- Batches4+4+2+2 tasks; three independent attempts per task; maximum12 trials.
- Planned36 results; no warm-ups counted. Pause new launches on infrastructure/provider blockers.

| Batch / Task | Completed | Passed | Timeouts | Evidence |
|---|---|---|---|---|
| 1 — claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | 0 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| 1 — termenv-preserve-ansi-resets | 3/3 | 1/3 | 0 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| 1 — csstree-shorthand-expansion-compression | 3/3 | 3/3 | 0 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| 1 — happy-dom-deterministic-intersectionobserver | 3/3 | 3/3 | 0 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| 2 — react-lead-form | 3/3 | 1/3 | 0 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| 2 — instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 2/3 | 0 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| 2 — helm-array-merge-strategies | 3/3 | 3/3 | 0 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| 2 — sqlfmt-create-table-ddl-formatting | 3/3 | 2/3 | 0 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| 3 — marimo-team__marimo-9754-noleak | 3/3 | 0/3 | 0 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| 3 — batched-eval-parity | 3/3 | 3/3 | 0 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| 4 — jeong-sik__masc-13209 | 3/3 | 3/3 | 2 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| 4 — agentjido__req_llm-908 | 3/3 | 1/3 | 1 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |

## Batch01 — Completed

12/12 valid results;10/12 passed;usage12/12;no exceptions/timeouts.

## Batch02 — Completed

12/12 valid results;8/12 passed;usage12/12;no exceptions/timeouts. Total24/36 completed,18passed;pass@1 final pending.

## Batch03 — Completed

6/6 valid results;3/6 passed;usage6/6;no exceptions/timeouts. Total30/36 completed,21passed.

## Batch04 — Completed

6/6 valid results;4/6 passed;usage6/6;3 agent timeouts. MASC3/3 passed;req_llm1/3 passed.

## Final results

- **pass@1: 69.44% (25/36)**
- pass@3: 91.67% (11/12)
- pass-all-3: 50.00% (6/12)
- Valid results36/36;usage36/36;agent timeouts3. No replacements.
- MASC yR74HSB cleanup query timed out;usage was exported. All trial containers are gone. Three early consistent SQLite backups remain local;only one late backup succeeded. Memory/swap contention observed during MASC;no causal claim about rewards.
- Full jobs and diagnostic databases remain local. No commits or push.

## Accounting audit

[Comparative leaderboard](../../leaderboard.md) contains normalized usage, estimated cost, total duration, and cross-harness limitations. All 36 counted trial results were checked against the local originals. Input includes cache. Usage counters agree with source session records or Skiller usage exports in all 36 attempts. Reasoning must not be added again to the reported output.
