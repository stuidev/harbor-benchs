# jeong-sik__masc-13209 — Completed with authorized operational replacements

Execution: `20261210-210458`. Skiller0.1.0b58;DeepSeek Flash;agent timeout×0.25. Three counted trials.

User explicitly authorized replacing all three original MASC attempts to address operational incidents, including failed usage collection and a cleanup timeout. The replacement decision was made after the repeat results were available, not to improve the score: counted MASC passes decreased from 3/3 to 2/3. Originals remain preserved and excluded, including all three original passing rewards.

Original job: `hard12-skiller-deepseek-20261210-210458-batch02`. Replacement job: `diagnostic-skiller-masc-x025-20261210-225646`.

| Trial | Accounting | Reward | Functional | Regression | Timeout | Exception | Evidence |
|---|---|---:|---|---|---|---|---|
| `4qUsN29` | Excluded original | 1 | 28/28 | 4/4 | Yes | AgentTimeoutError | [Result](trials/jeong-sik__masc-13209__4qUsN29/result.json), [verifier](trials/jeong-sik__masc-13209__4qUsN29/verifier/), [exception](trials/jeong-sik__masc-13209__4qUsN29/exception.txt) |
| `ACqn6W3` | Excluded original | 1 | 28/28 | 4/4 | Yes | AgentTimeoutError | [Result](trials/jeong-sik__masc-13209__ACqn6W3/result.json), [verifier](trials/jeong-sik__masc-13209__ACqn6W3/verifier/), [exception](trials/jeong-sik__masc-13209__ACqn6W3/exception.txt) |
| `EVuyaAV` | Excluded original | 1 | 28/28 | 4/4 | Yes | AgentTimeoutError | [Result](trials/jeong-sik__masc-13209__EVuyaAV/result.json), [verifier](trials/jeong-sik__masc-13209__EVuyaAV/verifier/), [exception](trials/jeong-sik__masc-13209__EVuyaAV/exception.txt) |
| `AdVNtJr` | Counted replacement | 0 | 7/28 | 4/4 | Yes | AgentTimeoutError | [Result](trials/jeong-sik__masc-13209__AdVNtJr/result.json), [verifier](trials/jeong-sik__masc-13209__AdVNtJr/verifier/), [exception](trials/jeong-sik__masc-13209__AdVNtJr/exception.txt) |
| `UmrCdac` | Counted replacement | 1 | 28/28 | 4/4 | No |  | [Result](trials/jeong-sik__masc-13209__UmrCdac/result.json), [verifier](trials/jeong-sik__masc-13209__UmrCdac/verifier/) |
| `p7fCQih` | Counted replacement | 1 | 28/28 | 4/4 | Yes | AgentTimeoutError | [Result](trials/jeong-sik__masc-13209__p7fCQih/result.json), [verifier](trials/jeong-sik__masc-13209__p7fCQih/verifier/), [exception](trials/jeong-sik__masc-13209__p7fCQih/exception.txt) |

## Usage

| Trial | Accounting | Total time | Input | Cache included | Output | Input+output |
|---|---|---|---:|---:|---:|---:|
| `4qUsN29` | Excluded | 26:46 | 2368860 | 2316928 | 23198 | 2392058 |
| `ACqn6W3` | Excluded | 27:41 | not reported | not reported | not reported | not reported |
| `EVuyaAV` | Excluded | 26:42 | 8878383 | 8792576 | 48487 | 8926870 |
| `AdVNtJr` | Counted | 26:57 | 7265928 | 7178496 | 39485 | 7305413 |
| `UmrCdac` | Counted | 13:01 | 5858572 | 5780096 | 37615 | 5896187 |
| `p7fCQih` | Counted | 26:32 | 1860302 | 1810048 | 22865 | 1883167 |

Counted results:3/3;passed2/3;timeouts2/3;usage3/3. Cache is included in input,not added again. Original missing usage remains missing,not imputed. Both replacement timeouts have cleanup remaining:[]. Resource pressure from compilation and swap was observed. Full jobs and runtime database backups remain local.
