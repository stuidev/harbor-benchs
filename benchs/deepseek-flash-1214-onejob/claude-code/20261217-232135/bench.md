# Benchmark Hard12 — Completed

- **Execution:** `20261217-232135`
- **Job:** `hard12-deepseek1214-onejob-claude-code-20261217-232135`
- **Dataset:** Hard12 v1.0.3; Harbor0.27.0.
- **Agent:** Claude Code2.1.336; DeepSeek deepseek-flash, revision1214 supplied by operator,API exposes alias.
- **Effort:** high explicit,verified output_config.effort high in two warmup HTTP200 requests,thinking adaptive.
- **Delegation:** Task,Agent,TeamCreate,TeamDelete,SendMessage blocked.
- **Mode:** one job,36planned trials,concurrency9,agentx0.4,originalverifierlimits,Docker task resource limits;network public.
- **Retry:** max1 per exception including timeout,exclude[];no retry solely for reward0;preserve all attempts and usage.
- **Completed results:** 36/36

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| `termenv-preserve-ansi-resets` | 3/3 | 0/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| `agentjido__req_llm-908` | 3/3 | 1/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| `batched-eval-parity` | 3/3 | 3/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `csstree-shorthand-expansion-compression` | 3/3 | 3/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 3/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 1/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| `jeong-sik__masc-13209` | 3/3 | 3/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 1/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| `react-lead-form` | 3/3 | 3/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 2/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

## Summary

- **Passed:** 26/36 (72.2%).
- **pass@3:** 11/12; **pass-all-3:** 7/12.
- **Job wall time:** 38:50; **mean total attempt time:** 8:36.
- **Usage:** 36/36; all session result usage totals match Harbor. Input includes cache; reasoning is part of output, not added twice.
- **Input:** 111,109,950; **cache:** 108,775,040; **output:** 2,162,960.
- **Estimated cost:** $1.9743 total, $0.0548/attempt, at historical USD/M rates 0.15 uncached input,0.003 cached input,0.60 output. Not verified current pricing or provider billing. Harbor recorded cost is not used for this comparison.
- **Exceptions / timeouts / retries:** 0 / 0 / 0. No blocked delegation tool calls observed. No excluded or replacement attempts, no separate error/retry consumption.
- All selected evidence byte-compared with original local job. Warmup and HTTP validation diagnostics remain local.
