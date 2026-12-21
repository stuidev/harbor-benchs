# Hard12 — Completed

Execution: `20261216-212813`. Hard12 v1.0.3; Harbor0.27.0; Claude Code2.1.336.
Model deepseek/deepseek-flash, endpoint https://api.deepseek.com/anthropic. Revision1214 supplied by operator, not exposed by API. Requested effort high; internal effort not independently confirmed. Agent timeout x0.3; original verifiers; task CPU/RAM limits; no automatic retries.
Delegation disabled using disallowed_tools=Task,Agent,TeamCreate,TeamDelete,SendMessage. Native init excludes these tools; no delegation observed in warm-up.
Plan4+4+2+2 tasks,3 independent attempts/task,36 results.

| Batch / Task | Completed | Passed | Timeouts | Evidence |
|---|---|---|---|---|
| 1 — claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | 0 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| 1 — termenv-preserve-ansi-resets | 3/3 | 0/3 | 0 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| 1 — csstree-shorthand-expansion-compression | 3/3 | 3/3 | 0 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| 1 — happy-dom-deterministic-intersectionobserver | 3/3 | 2/3 | 0 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| 2 — react-lead-form | 3/3 | 2/3 | 0 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| 2 — instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | 0 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| 2 — helm-array-merge-strategies | 3/3 | 3/3 | 0 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| 2 — sqlfmt-create-table-ddl-formatting | 3/3 | 3/3 | 0 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| 3 — marimo-team__marimo-9754-noleak | 3/3 | 2/3 | 0 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| 3 — batched-eval-parity | 3/3 | 2/3 | 0 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| 4 — jeong-sik__masc-13209 | 3/3 | 3/3 | 0 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| 4 — agentjido__req_llm-908 | 3/3 | 2/3 | 0 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |

## Batch01 — Completed

12/12 valid results;8/12 passed;usage12/12;no exceptions/timeouts.

## Batch02 — Completed

12/12 valid results;11/12 passed;usage12/12;no exceptions/timeouts.

## Batch03 — Completed

6/6 valid results;4/6 passed;usage6/6;no exceptions/timeouts.


## Batch04 — Completed

6/6 valid results;5/6 passed;usage6/6;no exceptions/timeouts.

## Final results

- **pass@1: 77.78% (28/36)**
- pass@3: 91.67% (11/12)
- pass-all-3: 50.00% (6/12)
- Valid results36/36;usage36/36;timeouts0;exceptions0. No benchmark replacements.
- No Task/Agent/TeamCreate/SendMessage tool calls found in collected native logs.
- Warm-ups excluded,including the original apt404 setup failure and the authorized successful repeat. Full jobs remain local.

## Accounting audit

[Comparative leaderboard](../../leaderboard.md) contains normalized usage, estimated cost, total duration, and cross-harness limitations. All 36 counted trial results were checked against the local originals. Input includes cache. Usage counters agree with source session records or Skiller usage exports in all 36 attempts. Reasoning must not be added again to the reported output.
