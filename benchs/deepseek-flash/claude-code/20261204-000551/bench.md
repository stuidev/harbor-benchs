# Benchmark Hard12 — Completed

- **Benchmark execution:** `20261204-000551`
- **Dataset:** Hard12 `v1.0.3`
- **Harbor:** `0.27.0`
- **Agent:** Claude Code `2.1.336`
- **Model and provider:** `deepseek-flash` / `deepseek/deepseek-flash`, DeepSeek
- **Configuration:** Native integration without patches. Requested reasoning effort high; internal effort was not independently confirmed. Endpoint: https://api.deepseek.com/anthropic.
- **Limits:** agent timeout multiplier ×0.25; original instructions and verifiers; CPU/RAM limits enforced without overrides; zero automatic retries.
- **Execution mode:** Two tasks × three trials, up to six concurrent trials; MASC and req_llm in separate batches.
- **Planned tasks:** 12
- **Planned trials:** 36
- **Completed results:** 36/36
- **Preserved attempts:** 39; attempts without valid rewards do not count.

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| **Batch 01 — Completed** | | | |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `termenv-preserve-ansi-resets` | 3/3 | 1/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Batch 02 — Completed** | | | |
| `csstree-shorthand-expansion-compression` | 3/3 | 3/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 1/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| **Batch 03 — Completed** | | | |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 2/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| `react-lead-form` | 3/3 | 2/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| **Batch 04 — Completed** | | | |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 3/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| **Batch 05a — Completed** | | | |
| `jeong-sik__masc-13209` | 3/3 | 3/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| **Batch 05b — Completed** | | | |
| `agentjido__req_llm-908` | 3/3 | 0/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| **Batch 06 — Completed** | | | |
| `batched-eval-parity` | 3/3 | 2/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 3/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

Benchmark summary: **36/36 completed results; 26/36 trials passed (72.2%)**. All tasks have three valid rewards; negative results are retained.

## Timing and usage

Means per counted attempt; replacement results included, excluded attempts omitted.

| Task | Mean agent time | Mean total time |
|---|---:|---:|
| `agentjido__req_llm-908` | 21:46 | 24:49 |
| `batched-eval-parity` | 16:24 | 23:38 |
| `claude-code-by-agents-recursive-delegation` | 4:21 | 6:20 |
| `csstree-shorthand-expansion-compression` | 6:59 | 9:10 |
| `happy-dom-deterministic-intersectionobserver` | 10:13 | 13:12 |
| `helm-array-merge-strategies` | 12:59 | 18:45 |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 4:06 | 5:55 |
| `jeong-sik__masc-13209` | 16:18 | 22:20 |
| `marimo-team__marimo-9754-noleak` | 7:48 | 12:41 |
| `react-lead-form` | 10:39 | 14:39 |
| `sqlfmt-create-table-ddl-formatting` | 13:22 | 16:12 |
| `termenv-preserve-ansi-resets` | 5:13 | 7:48 |

| Counter | Total | Coverage |
|---|---:|---|
| `n_input_tokens` | 225,743,721 | 36/36 |
| `n_cache_tokens` | 223,209,728 | 36/36 |
| `n_output_tokens` | 2,450,305 | 36/36 |
| `cost_usd` | 185.532454 | 36/36 |

Input includes cache; do not sum them. Missing counters or costs are not zero. Recorded costs are not reconciled provider billing.

## Incidents and exclusions

- Navidrome: three original NetworkConnectionError installation failures excluded; three authorized replacements count, with 2/3 passed. Installer unchanged; root cause unconfirmed. See the task report for all attempts.
- Warm-up warmup-claude-code-recursive-20261203-234230 and diagnostic claude-code-navidrome-install-diagnostic-020853 are excluded.
- No counted attempt has a recorded exception. Negative results are retained.
- The historical incident report is unavailable; historical diagnostic reports remain local.

## Evidence provenance

Documentation normalization only: no trials rerun and no selected result, verifier, or exception evidence changed. Full original jobs remain local under `jobs/`; original job and trial IDs remain in task reports and JSON evidence.
