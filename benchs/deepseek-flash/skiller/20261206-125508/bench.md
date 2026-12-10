# Benchmark Hard12 — Completed

- **Benchmark execution:** `20261206-125508`
- **Dataset:** Hard12 `v1.0.3`
- **Harbor:** `0.27.0`
- **Agent:** Skiller `0.1.0b58`
- **Model and provider:** `deepseek-flash` / `deepseek/deepseek-flash`, DeepSeek
- **Configuration:** adapter.skiller_agent:SkillerAgent; Python 3.14.4; repository profile, provider, and harness at ac052f5ff24a50088bb1b72e2b312ebef8acf48a. Historical b56 → b58 change; b58 reports usage. Endpoint: https://api.deepseek.com.
- **Limits:** agent timeout multiplier ×0.25; original instructions and verifiers; CPU/RAM limits enforced without overrides; zero automatic retries.
- **Execution mode:** Two tasks × three trials, up to six concurrent trials; MASC and req_llm ran together in batch 05 following authorization during batch 03.
- **Planned tasks:** 12
- **Planned trials:** 36
- **Completed results:** 36/36
- **Preserved attempts:** 36; attempts without valid rewards do not count.

| Task | Completed results | Passed | Evidence |
|---|---|---|---|
| **Batch 01 — Completed** | | | |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `termenv-preserve-ansi-resets` | 3/3 | 0/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Batch 02 — Completed** | | | |
| `csstree-shorthand-expansion-compression` | 3/3 | 1/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 0/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| **Batch 03 — Completed** | | | |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 3/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| `react-lead-form` | 3/3 | 2/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| **Batch 04 — Completed** | | | |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 2/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| **Batch 05 — Completed** | | | |
| `agentjido__req_llm-908` | 3/3 | 0/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| `jeong-sik__masc-13209` | 3/3 | 1/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| **Batch 06 — Completed** | | | |
| `batched-eval-parity` | 3/3 | 1/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 3/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

Benchmark summary: **36/36 completed results; 19/36 trials passed (52.8%)**. All tasks have three valid rewards; negative results are retained.

## Timing and usage

Means per counted attempt; replacement results included, excluded attempts omitted.

| Task | Mean agent time | Mean total time |
|---|---:|---:|
| `agentjido__req_llm-908` | 22:30 | 24:54 |
| `batched-eval-parity` | 13:49 | 16:13 |
| `claude-code-by-agents-recursive-delegation` | 4:39 | 5:55 |
| `csstree-shorthand-expansion-compression` | 6:05 | 7:28 |
| `happy-dom-deterministic-intersectionobserver` | 12:35 | 14:26 |
| `helm-array-merge-strategies` | 14:58 | 19:07 |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 6:24 | 9:59 |
| `jeong-sik__masc-13209` | 16:44 | 20:46 |
| `marimo-team__marimo-9754-noleak` | 10:07 | 12:19 |
| `react-lead-form` | 9:45 | 12:06 |
| `sqlfmt-create-table-ddl-formatting` | 20:12 | 22:49 |
| `termenv-preserve-ansi-resets` | 4:52 | 6:20 |

| Counter | Total | Coverage |
|---|---:|---|
| `n_input_tokens` | 141,952,924 | 29/36 |
| `n_cache_tokens` | 140,401,536 | 29/36 |
| `n_output_tokens` | 1,955,672 | 29/36 |
| `cost_usd` | not reported | 0/36 |

Input includes cache; do not sum them. Missing counters or costs are not zero. Recorded costs are not reconciled provider billing.

## Incidents and exclusions

- Seven AgentTimeoutError exceptions among counted trials; no replacements or limit changes. Marimo reached 750 s; req_llm, two MASC attempts, and one SQLfmt attempt reached 1350 s.
- Two MASC verifiers aborted due to active Dune processes, without effective tests. Recorded valid zeros were retained after user authorization to continue, without setup changes. See the [Dune incident](../../../../issues/skiller/2026-12-06-masc-dune-after-timeout.md).
- SQLfmt gRQ7ACr timed out but passed complete verification. The batch-02 review found no evidence of setup failure; negative results were retained.
- Batch 05 grouping changed with authorization: MASC and req_llm together, concurrency six.
- Warm-up excluded. First-to-last trial window: 2:21:28.968253. Token and cost coverage remains pending; 29/36 attempts have counters.

## Evidence provenance

Documentation normalization only: no trials rerun and no selected result, verifier, or exception evidence changed. Full original jobs remain local under `jobs/`; original job and trial IDs remain in task reports and JSON evidence.
