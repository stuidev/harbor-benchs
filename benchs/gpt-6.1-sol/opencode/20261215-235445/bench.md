# Hard12 — Completed

- Execution: 20261215-235445
- Dataset: ibragim-badertdinov/hard12@v1.0.3; local task definitions checked against pinned Sol copy.
- Harbor 0.27.0; OpenCode1.19.6; adapter.opencode.agent:OpenCodeAgent.
- Model openai/gpt-6.1-sol via Codex OAuth; medium.
- Agent timeout x0.25; setup/verifier original. CPU/memory task limits.
- No delegation: subagent_depth=0, task=deny, general/explore disabled. Snapshot=false.
- Three independent attempts per task; six concurrent trials; no automatic retries.
- Planned36; completed36; passed22; **pass@1 61.1%**; pass@3 83.3%; pass-all-3 50.0%.
- Warm-ups excluded.

| Batch / Task | Completed | Passed | Timeouts | Evidence |
|---|---|---|---|---|
| 01 — claude-code-by-agents-recursive-delegation | 3/3 | 1/3 | 0 | [Task report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| 01 — termenv-preserve-ansi-resets | 3/3 | 0/3 | 0 | [Task report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| 02 — csstree-shorthand-expansion-compression | 3/3 | 1/3 | 0 | [Task report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| 02 — marimo-team__marimo-9754-noleak | 3/3 | 3/3 | 0 | [Task report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| 03 — react-lead-form | 3/3 | 3/3 | 0 | [Task report](tasks/react-lead-form/react-lead-form.md) |
| 03 — instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | 0 | [Task report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| 04 — helm-array-merge-strategies | 3/3 | 1/3 | 0 | [Task report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| 04 — happy-dom-deterministic-intersectionobserver | 3/3 | 1/3 | 0 | [Task report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| 05 — jeong-sik__masc-13209 | 3/3 | 3/3 | 0 | [Task report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| 05 — agentjido__req_llm-908 | 3/3 | 0/3 | 0 | [Task report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| 06 — batched-eval-parity | 3/3 | 3/3 | 0 | [Task report](tasks/batched-eval-parity/batched-eval-parity.md) |
| 06 — sqlfmt-create-table-ddl-formatting | 3/3 | 3/3 | 0 | [Task report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

## Batch01 — Completed

6/6 valid results; 1/6 passed (16.7%). No exceptions/timeouts; usage6/6. Remaining batches not started. User authorized all remaining batches sequentially, with monitoring; pause on setup problems.

## Batch02 — Completed

6/6 valid results;4/6 passed. Usage6/6;no exceptions/timeouts.

## Batch03 — Completed

6/6 valid results;6/6 passed;usage6/6;no exceptions or timeouts.

## Batch04 — Paused: provider quota incident

HappyDOM: three observed reward1 results (14/14 functional,9/9 regression); rEfZwyx was interrupted by provider quota and remains under review. Helm: three observed reward0 results (0/47 functional,12/12 regression), all interrupted by quota; not classified as ordinary solution failures. Four attempts under review; no replacements authorized or launched. Two unaffected HappyDOM results already counted. All usage available; no timeouts. Original evidence retained locally.

Provider returned `usage_limit_reached`, reset 2026-12-16T02:43:30+00:00. No active containers; batches05–06 not launched. pass@1 final pending.

## Resumption

User authorized continuing after provider quota reset. Batch05 launched; batch04 interrupted attempts remain preserved and under review, no replacements launched. Final benchmark coverage remains incomplete until that review is resolved.

## Authorized full batch04 replacement

User excluded ALL six original batch04 attempts (Helm and HappyDOM), including the three observed HappyDOM passes. Preserve original evidence and usage separately; exclude all six from counted score, timing, and usage aggregates. Run six fresh attempts with unchanged configuration AFTER batch06; no best-of selection. Replacement pending. Counted results currently18/36, passed11, usage18/18; ongoing batch05 results not yet aggregated here.

## Batch05 — Completed

6/6 valid results;3/6 passed;usage6/6;no exceptions/timeouts.

## Batch06 — Completed

6/6 valid results;all passed;usage6/6;no exceptions/timeouts.

## Batch04 authorized replacement — Paused

Six fresh trials launched; all six originals remain excluded regardless of reward.

Provider incident: all six replacement attempts were interrupted by `usage_limit_reached`. Their observed zero rewards are not ordinary solution failures. The execution remains incomplete pending review; unaffected results30/36,20passed. No further attempts launched.

## Final closure — supersedes earlier progress snapshots

Second authorized full batch04 replacement completed: Helm1/3 and HappyDOM1/3. All36 counted results have valid rewards, usage and no exceptions/timeouts. Both earlier batch04 jobs remain excluded from all aggregates, including their passing attempts; preserved locally. Selected evidence for excluded provider errors awaits sensitive-header review before publication.

Input 39,975,692; Cache 38,105,011 (included in Input); Output 383,027. Mean total duration 11:32. Estimated USD/attempt 0.3162 using rates2/0.10/10 USD per million; not verified billing.
