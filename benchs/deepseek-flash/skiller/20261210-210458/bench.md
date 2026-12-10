# Hard12 — Completed (authorized operational MASC replacement)

Execution: `20261210-210458`. Hard12 v1.0.3; Harbor0.27.0; Skiller0.1.0b58; DeepSeek Flash. New system from main54b67c6; local adapter usage-on-timeout fix. Agent×0.25; original verifier limits;3 trials/task;9 concurrent;no automatic retries. Public agent network as previous execution; host allowlist is not a restrictive network policy. No retrospective replacements.

Completed results: **36/36**. **pass@1:21/36 (58.33%)**.

|Task|Completed|Passed|Timeouts|Evidence|
|---|---|---|---|---|
| **Batch01** |||||
| claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | 0/3 | [Report](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| termenv-preserve-ansi-resets | 3/3 | 1/3 | 0/3 | [Report](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| csstree-shorthand-expansion-compression | 3/3 | 1/3 | 0/3 | [Report](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| **Batch02** |||||
| marimo-team__marimo-9754-noleak | 3/3 | 1/3 | 3/3 | [Report](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | 0/3 | [Report](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| jeong-sik__masc-13209 | 3/3 | 2/3 | 2/3 | [Report](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| **Batch03** |||||
| react-lead-form | 3/3 | 2/3 | 0/3 | [Report](tasks/react-lead-form/react-lead-form.md) |
| helm-array-merge-strategies | 3/3 | 2/3 | 0/3 | [Report](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| happy-dom-deterministic-intersectionobserver | 3/3 | 3/3 | 0/3 | [Report](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| **Batch04** |||||
| agentjido__req_llm-908 | 3/3 | 0/3 | 3/3 | [Report](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| batched-eval-parity | 3/3 | 1/3 | 0/3 | [Report](tasks/batched-eval-parity/batched-eval-parity.md) |
| sqlfmt-create-table-ddl-formatting | 3/3 | 2/3 | 0/3 | [Report](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

Infrastructure incident: Docker predefined address pools exhausted at batch01 startup. No retries; inspect active work and preserve failed attempts.

User authorized one CSS replacement after orphan-network cleanup. Original infrastructure failure preserved and excluded(no reward);replacement job: `hard12-skiller-deepseek-20261210-210458-batch01-css-replacement01`. Other8trials unchanged.

Batch01 completed:9/9 valid results,5passed,0timeouts,usage9/9. CSS authorized replacement passed79/79functional+16715/16715regression;original failed setup preserved and excluded. Batch02 launched:Marimo+Navidrome+MASC,9trials.

Batch02 incident: MASC interrupted usage collection ACqn6W3 timed out;cleanup4qUsN29 timed out. Three MASC agent timeouts observed,final rewards pending. New launches paused;active verifiers monitored.

Batch02 closed:9/9 valid rewards,7passed. MASC3/3passed (28/28functional,4/4regression each) with3agent timeouts. Total18/36valid,12passed,6timeouts. Usage17/18;MASC ACqn6W3 usage missing due collection TimeoutError. Cleanup4qUsN29 timed out. All containers now stopped/removed. Paused pending incident review before batch03;no pending alarms.

User authorized continuation: retain MASC ACqn6W3 provisionally;review missing usage at end. Batch03 launched React+Helm+HappyDOM,9trials. Prior pause notes superseded;no replacements.

Batch03 completed:9/9valid,7passed,0timeouts,usage9/9. Batch04 launched req_llm+Batched+SQLfmt,9trials. Overall27/36valid,19passed,6timeouts,usage26/27.

## Final audit

36/36 valid counted results;22/36 passed (61.11%). pass@3:11/12 (91.67%);pass-all-3:4/12 (33.33%). Agent timeouts:9. Usage available:35/36;missing usage is not zero.

Batch04 completed9/9 results,3passed: req_llm0/3 (14,12,13 of17functional;385/385regression each),Batched1/3,SQLfmt2/3 (32,28,32 of32functional;1272/1272regression each). Req_llm3timeouts,usage and cleanupremaining[] preserved.

MASC ACqn6W3 passing reward retained provisionally per user authorization;usage export failed. Final inspection found no interrupted-status.json or usage export,indicating timeout occurred during final status collection before usage query. Original runtime container no longer exists;runtime database was not exported. Usage not recovered from available trial artifacts. No result rewritten or imputed. MASC4qUsN29 cleanup timeout remains documented. Observed resource contention is a comparability limitation,not proven causation.

One authorized CSS replacement for setup network failure included;failed original preserved and excluded(no reward). No other retries or replacements. Historical executions unchanged. No active containers or pending follow-up alarms;no commits or push.

## Authorized MASC replacement — supersedes preceding totals

User authorized replacing all three MASC trials with `diagnostic-skiller-masc-x025-20261210-225646` to address operational incidents, including failed usage collection and a cleanup timeout. Authorization followed availability of the repeat results; replacements were not selected to improve the score. Original 3/3 passing attempts are preserved and excluded; replacement 2/3 passes are counted. The total decreased from 22/36 to 21/36, with complete token usage for all counted attempts. Historical audit entries above describe the pre-replacement state and are superseded by this section.

- **pass@1:21/36 (58.33%)**.
- **pass@3:11/12 (91.67%)**.
- **pass-all-3:3/12 (25.00%)**.
- Valid counted results:36/36;agent timeouts:8;usage coverage:36/36.
- Input:224,364,283;Cache:222,223,616;Cache hit:99.05%;Output:2,436,429.
- Estimated cost:2.44962830USD;mean per counted attempt:0.0680USD at off-peak rates0.15/0.003/0.60USD per million uncached input/cached input/output tokens. Not verified billing.
- Mean total time per counted attempt:14:59 (setup+agent+verification).

Full original jobs and database backups remain local;selected result/verifier/exception evidence is preserved for all six MASC attempts.
