# Explain ResolveIQ in your own words

## 60-second introduction
ResolveIQ is an evidence-first agent that owns an issue from intake to verification. The LLM proposes a classification and extracts facts, but cannot execute arbitrary operations. The orchestrator checks missing context, selects a bounded tool, stores evidence and controls state transitions. A dashboard bug is reproduced by comparing the application result with an independent SQL calculation, then a patch is tested on a temporary copy. A reviewer must approve the result, and the requester confirms closure. If evidence contradicts the original assumption, the agent changes its classification; if tests fail, it escalates with the full investigation. For features it preserves versions, asks for measurable outcomes and requests approval before creating a ticket.

## Likely questions
**Why custom orchestration instead of LangGraph?** A small explicit state machine is transparent and testable; a graph framework could help when parallel tools, checkpoints or distributed execution become necessary.

**How is this different from a chatbot?** It executes authorized tools, stores decisions, and follows a case across multiple conversations. It is not merely generating text.

**How do you prevent hallucinations?** Model facts must be grounded in literal user spans, evidence is kept separately, and backend state gates prevent approval or closure from model text. This reduces, not eliminates, hallucinations.

**How do you handle incorrect classification?** Initial bug classification is provisional. A 403 plus an active dialer policy changes it to operational; the transition records why. No exception is granted automatically.

**Why not build RAG with a vector DB?** Four policies do not justify embeddings. Topic/version lookup is predictable. At scale I'd add hybrid retrieval with document ACL, freshness and provenance.

**What if an AI-generated patch fails?** Each attempt is isolated and tested. Failure evidence persists. Retry is bounded; an unresolved issue escalates with diagnostics rather than merging an unsafe patch.

**How do conflicting stakeholders work?** Keep the previous confirmed value, persist the proposed value, block approval and ask a reviewer. On resolution, regenerate a versioned PRD.

**How do you measure quality?** Distinguish workflow invariants (tested offline) from model accuracy (requires a labeled holdout). Measure classification F1, grounded fact precision, redundant questions, unsafe actions, verified closure, latency and cost.

**Why SQLite?** No infrastructure dependency and easy restart demo. At scale use Postgres, per-case optimistic concurrency, a durable job queue and a transactional outbox.

**What is your biggest limitation?** Bounded sandbox adapters and no real remote PR. I'd implement least-privilege GitHub App integration with protected branches, CI status and reviewer approval before connecting actual repos.

## Live modification practice
1. Read `advance`, `ask`, `investigate`, `repair`, and `action` in `engine.py`.
2. Add a `constraints` requirement for product features to the required list. Update tests and demo input; show why the agent asks one extra question.
3. Modify `sandbox/fixtures.json` by adding a settled transaction; expected and actual should be recomputed by SQL and service, respectively.
4. Add a new regression for `refunded` or mixed statuses; rerun tests.
5. Implement a new adapter for a third service using an allowlisted read-only tool and test the no-tool path.
6. Explain the limits of demo bearer tokens and replace with actual authentication in a future iteration.

Do not memorize claims you cannot demonstrate. Disclose AI assistance and the parts you reviewed or extended yourself.
