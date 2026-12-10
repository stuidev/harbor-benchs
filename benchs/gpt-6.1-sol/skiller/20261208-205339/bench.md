# Hard12 — Completed (authorized replacements)

- Execution: 20261208-205339
- Dataset: ibragim-badertdinov/hard12@v1.0.3 (explicitly downloaded, local pinned copy).
- Harbor 0.27.0; agent Skiller 0.1.0b58; adapter adapter.skiller.agent:SkillerAgent.
- Model/provider: gpt-6.1-sol / Codex.
- Profile: harness/sk-harbor/profile.json; providers: harness/sk-harbor/providers.json.
- Wheel SHA256: 5063689b5c335584786672905a8d276079a4afe5cf58d2e3bda45ef01749bba8
- Plan: alphabetical task IDs; 1 task at a time, 3 independent parallel trials. 36 valid results required.
- Agent timeout multiplier: 0.25 (latest user instruction). Verifier/setup limits unchanged.
- Retries: 0; infrastructure errors pause launches; replacements require authorization.
- CPU/memory limits enforced. Hosts: chatgpt.com, auth.openai.com; public policies remain public.
- Counted results: 36/36; passed: 28/36 (77.78%). Six original attempts excluded: all original SQLfmt and MASC trials; complete authorized replacement sets counted.
- Sol hello-world warm-up passed 2/2 tests, reward 1; excluded. Original local job warmup-sol-hello-20261208-01. Previous Luna execution aborted and separate.
- No Git publication actions authorized.

| Batch / Task | Agent limit | Verifier limit | Completed | Passed | Evidence |
|---|---:|---:|---|---|---|
| 01 — agentjido__req_llm-908 | 1350 s | 3600 s | 3/3 | 0/3 | [Task](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| 02 — batched-eval-parity | 7200 s | 900 s | 3/3 | 3/3 | [Task](tasks/batched-eval-parity/batched-eval-parity.md) |
| 03 — claude-code-by-agents-recursive-delegation | 1350 s | 1800 s | 3/3 | 3/3 | [Task](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| 04 — csstree-shorthand-expansion-compression | 1350 s | 1800 s | 3/3 | 3/3 | [Task](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| 05 — happy-dom-deterministic-intersectionobserver | 1350 s | 1800 s | 3/3 | 3/3 | [Task](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| 06 — helm-array-merge-strategies | 1350 s | 1800 s | 3/3 | 2/3 | [Task](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| 07 — instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 750 s | 3000 s | 3/3 | 3/3 | [Task](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| 08 — jeong-sik__masc-13209 | 1350 s | 3600 s | 3/3 replacements | 3/3 | [Task](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| 09 — marimo-team__marimo-9754-noleak | 750 s | 3000 s | 3/3 | 3/3 | [Task](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| 10 — react-lead-form | 7200 s | 900 s | 3/3 | 3/3 | [Task](tasks/react-lead-form/react-lead-form.md) |
| 11 — sqlfmt-create-table-ddl-formatting | 1350 s | 1800 s | 3/3 replacements | 2/3 | [Task](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| 12 — termenv-preserve-ansi-resets | 1350 s | 1800 s | 3/3 | 0/3 | [Task](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |

Original MASC dependency incident preserved in task report. Subsequently user authorized replacing all three MASC trials, including original pass. Original SQLfmt set replaced on user report of connection corruption (not independently established). No best-of selection; both entire replacement sets counted.

## Counted usage and timing

Summed recorded trial wall time (parallel work, not benchmark elapsed): 16048 seconds. Input tokens: 9314705; cache tokens: 7965952; output tokens: 254379. Cache included in input. Cost not reported; not zero, no provider billing verified. Excluded attempts not included in these totals.
