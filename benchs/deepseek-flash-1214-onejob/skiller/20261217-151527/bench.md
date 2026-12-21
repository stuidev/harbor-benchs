# Benchmark Hard12 — Completed

- **Benchmark execution:** `20261217-151527`
- **Dataset:** Hard12 v1.0.3
- **Harbor:** 0.27.0
- **Agent:** Skiller 0.1.0b58
- **Model and provider:** `deepseek-flash`, DeepSeek; revision 1214 supplied by operator, not exposed by API.
- **Configuration:** `adapter.skiller.agent:SkillerAgent`; wheel `dist/skiller-0.1.0b58-py3-none-any.whl`; `harness/sk-harbor/profile.json` and `harness/sk-harbor/providers.json`.
- **Execution mode:** one job, continuous queue, concurrency 9; three independent attempts per task.
- **Limits:** agent multiplier 0.4; original verifier limits; Docker task CPU and memory limits; effective network policy public.
- **Retry policy:** at most one retry per exception including timeout; reward 0 alone does not trigger a retry. Actual retries: 0.
- **Source job:** `test-skiller-singlejob-20261217-151527`
- **Completed results:** 36/36; all with usage; no exceptions or timeouts.
- **Wall time:** 1 h 2 min 26 s (job timestamp difference).

This is a separate benchmark configuration, not a replacement for the four-job x0.3 execution. Warm-ups and diagnostics are excluded.

| Task | Completed results | Passed | Evidence |
|---|---:|---:|---|
| **Single-job queue** | | | |
| `datacurve/termenv-preserve-ansi-resets` | 3/3 | 0/3 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| `ibragim-badertdinov/agentjido__req_llm-908` | 3/3 | 2/3 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| `ibragim-badertdinov/batched-eval-parity` | 3/3 | 2/3 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| `ibragim-badertdinov/claude-code-by-agents-recursive-delegation` | 3/3 | 2/3 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `ibragim-badertdinov/csstree-shorthand-expansion-compression` | 3/3 | 2/3 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `ibragim-badertdinov/happy-dom-deterministic-intersectionobserver` | 3/3 | 3/3 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `ibragim-badertdinov/helm-array-merge-strategies` | 3/3 | 2/3 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| `ibragim-badertdinov/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 2/3 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| `ibragim-badertdinov/jeong-sik__masc-13209` | 3/3 | 3/3 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| `ibragim-badertdinov/marimo-team__marimo-9754-noleak` | 3/3 | 1/3 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| `ibragim-badertdinov/react-lead-form` | 3/3 | 1/3 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| `ibragim-badertdinov/sqlfmt-create-table-ddl-formatting` | 3/3 | 3/3 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

Benchmark summary: **23/36 passed (63.9%)**. pass@3: 11/12; pass-all-3: 3/12.
Mean total attempt time: 12:32. Estimated cost: $2.0659 total, $0.0574/attempt, using historical rates 0.15/0.003/0.60 USD per million uncached input/cached input/output tokens. Not verified current pricing or provider billing.

Full original jobs and working logs remain local. All selected result and verifier files were copied unchanged and byte-compared with originals. No replacements or excluded attempts.
