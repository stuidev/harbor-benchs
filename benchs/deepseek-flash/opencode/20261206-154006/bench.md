# Benchmark Hard12 — Completed

- **Benchmark execution:** `20261206-154006`
- **Dataset:** Hard12 `v1.0.3`
- **Harbor:** `0.27.0`
- **Agent:** OpenCode `1.19.6`
- **Model and provider:** `deepseek-flash` / `deepseek/deepseek-flash`, DeepSeek
- **Configuration:** Native integration initially; adapter.opencode_agent:OpenCodeAgent from the Marimo replacements and in batches 3–4, aligning NVM and XDG_CONFIG_HOME. Change authorized. Reasoning effort was not specified by OpenCode; DeepSeek documents high by default, without an HTTP capture to verify individual requests. Endpoint: https://api.deepseek.com.
- **Limits:** agent timeout multiplier ×0.25; original instructions and verifiers; CPU/RAM limits enforced without overrides; zero automatic retries.
- **Execution mode:** Three tasks × three trials, up to nine concurrent trials; batches do not overlap.
- **Planned tasks:** 12
- **Planned trials:** 36
- **Completed results:** 36/36
- **Preserved attempts:** 46; attempts without valid rewards do not count.

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| **Batch 01 — Completed** | | | |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `csstree-shorthand-expansion-compression` | 3/3 | 3/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `termenv-preserve-ansi-resets` | 3/3 | 0/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Batch 02 — Completed** | | | |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 1/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 1/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| `react-lead-form` | 3/3 | 3/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| **Batch 03 — Completed** | | | |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 3/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 2/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| **Batch 04 — Completed** | | | |
| `agentjido__req_llm-908` | 3/3 | 0/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| `batched-eval-parity` | 3/3 | 2/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| `jeong-sik__masc-13209` | 3/3 | 2/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |

Benchmark summary: **36/36 completed results; 23/36 trials passed (63.9%)**. All tasks have three valid rewards; negative results are retained.

## Timing and usage

Means per counted attempt; replacement results included, excluded attempts omitted.

| Task | Mean agent time | Mean total time |
|---|---:|---:|
| `agentjido__req_llm-908` | 20:17 | 21:15 |
| `batched-eval-parity` | 15:43 | 23:37 |
| `claude-code-by-agents-recursive-delegation` | 4:45 | 6:35 |
| `csstree-shorthand-expansion-compression` | 6:54 | 8:08 |
| `happy-dom-deterministic-intersectionobserver` | 8:40 | 10:13 |
| `helm-array-merge-strategies` | 11:00 | 14:49 |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 4:15 | 5:52 |
| `jeong-sik__masc-13209` | 16:19 | 18:32 |
| `marimo-team__marimo-9754-noleak` | 9:05 | 11:27 |
| `react-lead-form` | 9:22 | 11:12 |
| `sqlfmt-create-table-ddl-formatting` | 8:36 | 11:10 |
| `termenv-preserve-ansi-resets` | 5:24 | 6:54 |

| Counter | Total | Coverage |
|---|---:|---|
| `n_input_tokens` | 178,226,704 | 36/36 |
| `n_cache_tokens` | 175,714,304 | 36/36 |
| `n_output_tokens` | 617,583 | 36/36 |
| `cost_usd` | 2.194138512 | 36/36 |

Input includes cache; do not sum them. Missing counters or costs are not zero. Recorded costs are not reconciled provider billing.

## Incidents and exclusions

- Marimo: three NVM installation failures, three startup failures, and three verifier-disabled attempts excluded. Original attempts and diagnostic evidence remain traceable in the task report; authorized final replacements passed 1/3. See the [NVM incident](../../../../issues/opencode/2026-12-06-marimo-nvm-install.md).
- MASC: one timeout left Dune active and blocked verification; recorded valid zero retained without replacement. Other attempts passed 28/28 functional and 4/4 regression tests.
- Batched: three NonZeroAgentExitCodeError exceptions; EPIPE confirmed in the first two attempts. Verification completed with rewards 1, 0, 1, retained without replacement.
- req_llm: one timeout; all three executed tests and received reward 0.
- Warm-ups and diagnostics are excluded. No active containers remained at closure. Final alarm 44844a3e-b85e-4114-bd91-c27493b0d152 was delivered and deleted; no pending alarms remained.
- Counted-results window: 2026-12-06 15:40:15.203074+00:00 to 18:15:21.640918+00:00 (2:35:06.437844), including pauses and diagnostics; not agent-only time.

## Evidence provenance

Documentation normalization only: no trials rerun and no selected result, verifier, or exception evidence changed. Full original jobs remain local under `jobs/`; original job and trial IDs remain in task reports and JSON evidence.
