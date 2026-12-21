# Benchmark Hard12 — Completed

- Execution: `20261217-004614`
- Dataset: Hard12 v1.0.3;Harbor0.27.0
- Agent: Pi1.8.0 via adapter.pi.agent:PiAgent (NVM path fix).
- Model: deepseek/deepseek-flash,DeepSeek;1214 revision identified by user,not exposed by API.
- Configuration: high reasoning;context1000000;openai-completions API;https://api.deepseek.com. No extensions or MCP added. Warm-up used write tool;no delegation observed.
- Docker task CPU/RAM limits;agent timeout x0.3;original verifier limits;no automatic retries.
- Plan:4+4+2+2 tasks,3trials each,36counted results;sequential batches.
- Effective network policy: public;host allowlist does not restrict it.
- Separate hello-world warm-up passed2/2,reward1,usage available,no exception;excluded.

| Batch / Task | Completed results | Passed | Timeouts | Evidence |
|---|---|---|---|---|
| 01 — claude-code-by-agents-recursive-delegation | 3/3 | 2/3 | 0 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| 01 — termenv-preserve-ansi-resets | 3/3 | 0/3 | 0 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| 01 — csstree-shorthand-expansion-compression | 3/3 | 2/3 | 0 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| 01 — happy-dom-deterministic-intersectionobserver | 3/3 | 2/3 | 0 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| 02 — react-lead-form | 3/3 | 0/3 | 0 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| 02 — instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | 0 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| 02 — helm-array-merge-strategies | 3/3 | 2/3 | 0 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| 02 — sqlfmt-create-table-ddl-formatting | 3/3 | 1/3 | 0 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| 03 — marimo-team__marimo-9754-noleak | 3/3 | 2/3 | 0 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| 03 — batched-eval-parity | 3/3 | 1/3 | 0 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| 04 — jeong-sik__masc-13209 | 3/3 | 3/3 | 0 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| 04 — agentjido__req_llm-908 | 3/3 | 2/3 | 0 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |


## Final results

- **pass@1:55.56% (20/36)**
- pass@3:83.33% (10/12)
- pass-all-3:16.67% (2/12)
- Completed results36/36;usage36/36;timeouts0;exceptions0 among counted results.
- All four batches completed;37 benchmark attempts preserved,36 counted. Warm-up excluded.

## Authorized setup replacement

Marimo `ofkZobV` failed during NVM Node22 installation before agent execution,without reward or usage. User explicitly authorized a single replacement: `wnDJvoi`,reward1. Original attempt and error are preserved in the Marimo task report;only the replacement enters score,usage and timing totals. No other replacements. Full original jobs remain local.

## Accounting audit

[Comparative leaderboard](../../leaderboard.md) contains normalized usage, estimated cost, total duration, and cross-harness limitations. All 36 counted trial results were checked against the local originals. Input includes cache. Usage counters agree with source session records or Skiller usage exports in all 36 attempts. Reasoning must not be added again to the reported output.
