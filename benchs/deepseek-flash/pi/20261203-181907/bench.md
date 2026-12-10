# Benchmark Hard12 — Completed

- **Benchmark execution:** `20261203-181907`
- **Dataset:** Hard12 `v1.0.3`
- **Harbor:** `0.27.0`
- **Agent:** Pi `1.8.0`
- **Model and provider:** `deepseek-flash` / `deepseek/deepseek-flash`, DeepSeek
- **Configuration:** Explicit high reasoning effort and 1,000,000 context according to the original configuration. Native integration initially; local NVM adapter from the Marimo replacements. Endpoint: https://api.deepseek.com.
- **Limits:** agent timeout multiplier ×0.25; original instructions and verifiers; CPU/RAM limits enforced without overrides; zero automatic retries.
- **Execution mode:** Two tasks × three trials, up to six concurrent trials; MASC and req_llm in separate batches.
- **Planned tasks:** 12
- **Planned trials:** 36
- **Completed results:** 36/36
- **Preserved attempts:** 42; attempts without valid rewards do not count.

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| **Batch 01 — Completed** | | | |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `termenv-preserve-ansi-resets` | 3/3 | 0/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Batch 02 — Completed** | | | |
| `csstree-shorthand-expansion-compression` | 3/3 | 2/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 1/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| **Batch 03 — Completed** | | | |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 0/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| `react-lead-form` | 3/3 | 0/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| **Batch 04 — Completed** | | | |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 3/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| **Batch 05a — Completed** | | | |
| `jeong-sik__masc-13209` | 3/3 | 2/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| **Batch 05b — Completed** | | | |
| `agentjido__req_llm-908` | 3/3 | 0/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| **Batch 06 — Completed** | | | |
| `batched-eval-parity` | 3/3 | 0/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 3/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

Benchmark summary: **36/36 completed results; 17/36 trials passed (47.2%)**. All tasks have three valid rewards; negative results are retained.

## Timing and usage

Means per counted attempt; replacement results included, excluded attempts omitted.

| Task | Mean agent time | Mean total time |
|---|---:|---:|
| `agentjido__req_llm-908` | 19:05 | 21:36 |
| `batched-eval-parity` | 4:21 | 6:35 |
| `claude-code-by-agents-recursive-delegation` | 4:17 | 5:59 |
| `csstree-shorthand-expansion-compression` | 7:12 | 8:41 |
| `happy-dom-deterministic-intersectionobserver` | 12:29 | 14:46 |
| `helm-array-merge-strategies` | 14:12 | 19:05 |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 4:04 | 6:22 |
| `jeong-sik__masc-13209` | 11:48 | 17:30 |
| `marimo-team__marimo-9754-noleak` | 7:23 | 10:08 |
| `react-lead-form` | 1:45 | 4:20 |
| `sqlfmt-create-table-ddl-formatting` | 11:03 | 13:30 |
| `termenv-preserve-ansi-resets` | 6:58 | 8:37 |

| Counter | Total | Coverage |
|---|---:|---|
| `n_input_tokens` | 137,122,565 | 36/36 |
| `n_cache_tokens` | 134,683,766 | 36/36 |
| `n_output_tokens` | 1,730,882 | 36/36 |
| `cost_usd` | not reported | 0/36 |

Input includes cache; do not sum them. Missing counters or costs are not zero. Recorded costs are not reconciled provider billing.

## Incidents and exclusions

- Marimo: six installation failures and one install-only diagnostic excluded; only the three marimo-fixed-v2 replacements count (1/3 passed). Local export NVM_DIR and mkdir installation fixes changed the integration; the first fix failed and the second was validated.
- MASC: one 1350 s AgentTimeoutError with valid reward 0; Dune blocked verification before effective tests. The recorded zero is retained.
- Warm-up warmup-pi-recursive-20261203-174955 is excluded.
- Historical alarm incidents included database-is-locked errors and stale states; they were not independently reverified during migration. The historical Marimo incident report is unavailable.

## Historical billing

The historical report attributes 1.808400348 USD of API billing to this series (1,700 requests in a user-supplied export), and 0.032101962 USD to the excluded warm-up. The cited CSV/export is unavailable in this repository copy; this attribution has not been independently reconciled during migration.

## Evidence provenance

Documentation normalization only: no trials rerun and no selected result, verifier, or exception evidence changed. Full original jobs remain local under `jobs/`; original job and trial IDs remain in task reports and JSON evidence.
