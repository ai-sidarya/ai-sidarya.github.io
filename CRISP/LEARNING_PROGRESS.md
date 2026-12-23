# CRISP | Technical Learning Progress

**Owner:** Sid (Siddhant Arya)  
**Interview readiness checkpoint:** January 5, 2027  
**Current stage:** Agent architecture and evals conceptual foundation; first Python implementation pending review.

## Proficiency scale
0 = unfamiliar; 1 = fundamentals; 2 = can explain/apply in design; 3 = independently implement/test/debug; 4 = design/evaluate/defend production tradeoffs. Assessments are provisional and based on observed evidence, not assumptions of production experience.

## Dashboard
| Domain | Verified coaching assessment | Remaining evidence |
|---|---|---|
| Production agent architecture | Level 2 conceptual | Full working agent, durable orchestration, observable runs |
| Conditional orchestration | Level 2 conceptual | Conditional routing implementation and tests |
| Agent evaluation | Level 2 conceptual | Labeled dataset, trajectory/safety evals, regression baseline |
| State management / recovery | Level 1 | Reconciliation and safe retries implemented |
| Distributed systems overall | Level 1 provisional | APIs, concurrency, retry/idempotency design evidence |
| Shared AI infrastructure | Not assessed | Inference gateway, embeddings, retrieval, model lifecycle |
| Hands-on Python | Not assessed | Sid-authored runnable module and tests |
| Hands-on AWS | Not assessed | Small deployment, monitoring, IAM, and cost controls |

## Evidence from the coaching exercises
1. **System framing:** Sid asked about CI workload/concurrency/runtime, structured error codes, mitigations, and automation boundaries.
2. **Risk and policy:** Proposed minor-versus-major dependency update rules, approved configuration reference, and human escalation. Learned that version numbers alone do not guarantee safety and the AI must not enforce its own policy.
3. **Failure detection:** Described real build-system practice of comparing configuration deltas before expensive runs, potentially avoiding 45-minute failures; considered stakeholder alerts, branch state, and trend timestamps.
4. **Change isolation:** Proposed a distinct infrastructure PR, CI verification, and controlled merge. Still needs explicit recovery from partial side effects.
5. **Distributed reconciliation:** Initially proposed assuming failure when the CI API was unavailable; corrected to `UNKNOWN`, safe blockage, retries, and querying authoritative CI job/commit evidence.
6. **Conditional orchestration:** Proposed cheap category prechecks, ranked hypotheses, and selective tool execution; learned to calibrate confidence and revisit hypotheses after contradictory evidence.
7. **Evals:** Rejected unrestricted deployment based on 85/100 classified correctly; suggested more data and priority investigation of misclassifications. Learned to weight error severity over arbitrary 90-95% accuracy targets.
8. **Performance:** Identified accuracy/evidence, unnecessary tool calls, latency, and cost; learned to compare latency with an explicit SLO rather than assuming 90 seconds is always catastrophic.

## Current assignment | In progress
**Python `LogClassifier` v0**
- Create a pure Python function accepting a log string and returning one of `DEPENDENCY`, `COMPILER`, `INFRASTRUCTURE`, `UNKNOWN`.
- Start with deterministic keyword rules: no model, orchestration framework, or cloud.
- Sid writes the first pass and then obtains critique.
- Evidence for completion: code reviewed, sample executions, and tests covering at least ordinary, empty, mixed-case, and ambiguous input.

## Future milestones | Not started
1. Improve classifier and test quality/evidence fields.
2. Implement conditional routing with limits.
3. Add persistent job state, retries and reconciliation.
4. Introduce AI-assisted analysis and labeled evals.
5. Trace tools/latency/tokens and monitor quality.
6. Add reusable inference gateway, embeddings, and vector retrieval.
7. Deploy a small AWS service and document architecture tradeoffs.

## Progress log
| Date | Objective | Evidence and result | Status | Next action |
|---|---|---|---|---|
| Dec 2026 | Conceptual foundations of agent design and evaluation | Verbal reasoning exercises completed; no hands-on Python work verified | Completed (conceptual only) | Sid writes `LogClassifier` v0 |
| Dec 22, 2026 | Review LogClassifier v0 and exercise edge cases | Reviewed the initial `classify_log_message` implementation and ran sample executions: dependency, compiler, infrastructure, empty, mixed-case, and mixed-keyword inputs behaved deterministically; no test file or formal test run exists yet | In progress | Sid adds a small test table and chooses/documented behavior for ambiguous multi-category logs |
| Dec 22, 2026 | Verify CRISP initial commit and repository state | Verified commit `082ad16` (“Initial commit for CRISP”) and a clean `main` tracking `origin/main`; current `crisp.py` is empty, so the classifier implementation is not present in the committed workspace | In progress | Sid writes the initial deterministic classifier in `crisp.py`, then we review and test it |
| Dec 22, 2026 | Add structured diagnosis result in `crisp.py` | Added `category`, original `message`, and `requires_investigation` fields in `crisp.py` (assistant-generated per request; no independent implementation claimed). Pylance reported no syntax errors; script output and an `UNKNOWN`-branch check matched the requested dictionary; all 17 pytest tests passed. `log_classifier.py` was not modified. | Completed (requested change) | Sid reviews the resulting dictionary; next exercise can make the log message caller-supplied |

## Update rules
During **each meaningful VS Code Copilot session**, follow the mandatory update workflow in `AGENTS.md`. Agent mode may edit this file interactively; Ask mode should propose an entry without claiming the file was updated. Record only verified results, preserve history, and explain changes to Sid. There is **no background monitoring**.

## Check-in entry template
- **Date:**
- **Objective:**
- **Observed evidence (file, test, explanation):**
- **Result/status:**
- **Assessment change and justification:**
- **Gap/blocker:**
- **Next smallest task:**
