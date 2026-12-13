# Architecture and design

## The evidence contract
A model suggestion is not a verified fact. Explicit stakeholder facts are separate from tool observations. Each case stores evidence IDs, classification transitions, conflicting claims, PRD versions, approvals, tickets and audit events. An unsupported request must be clarified or escalated; a failing test cannot create a reviewable patch. The agent never mutates the original sandbox source.

```mermaid
flowchart TD
 U[Requester / reviewer / engineer] --> API[FastAPI + role gate]
 API --> O[Case orchestrator]
 O --> P[LLM intent and question proposal]
 P --> V[Validate fields and type]
 V --> O
 O <--> D[(SQLite case state)]
 O --> K[Versioned knowledge]
 O --> T[Allowlisted sandbox tools]
 T --> S[SQL ledger / API / source / logs]
 T --> R[Temporary candidate + regression tests]
 O --> H[Human approval / conflict resolution]
 H --> O
 O --> F[Ticket and follow-up / verification]
 F --> O
```

## Workflow states
`new -> needs_context -> awaiting_approval -> in_progress -> awaiting_verification -> closed` is a common feature path. Bug fixes can skip `in_progress` after local review and fresh tests. `conflict`, `escalated`, `duplicate`, and `reopened` are alternate states; not every case follows the same order. The reviewer resolves conflicting facts explicitly. Approved PRD revisions retain earlier versions. No case is closed merely because a patch passed tests.

## Data and tools
- SQLite `cases(id, body)` stores JSON state atomically per write; actor, timestamps and details appear in the audit list. Single-process lock serializes mutation. Evidence IDs are scoped to a case.
- Planner receives prior facts, current classification and latest message; output is constrained to known types, topic adapters and verbatim fact spans. The optional question is accepted only for a missing required field. Offline fallback is rule-based, not an LLM.
- Sandbox ledger loads synthetic transaction rows into SQLite and computes a policy-based SQL SUM independently of the buggy implementation. Reproduction calls the same function exposed by the sandbox API. The dialer checks a synthetic time-window configuration; logs are fixture records. Tool routing is implemented in Python, never arbitrary model-generated shell or SQL.
- Repair uses narrow source transformations on a temporary copy; tests run in a separate Python process with timeout. Failed candidate evidence is retained. Approval triggers a fresh test run. Patch diff remains inspectable in a local review proposal. No production credentials exist.
- Versioned knowledge identifies active and superseded policies; closed related cases are surfaced as historical evidence, not treated as truth. Duplicate detection is normalized exact text for active cases.
- Follow-up scheduler checks active cases every 30 seconds and records reminders when the configured interval elapses (default 24h). Manual follow-up is available. Internal inbox only.

## Threat model and operational tradeoffs
The model is untrusted, cannot directly invoke arbitrary commands, cannot bypass state transitions, and cannot approve its own artifacts. Server-side role checks gate mutations. Synthetic logs may still contain untrusted text; treat them as data. Demo bearer tokens intentionally provide role impersonation for evaluation. Production needs identity, tenant isolation, encrypted secrets, immutable audit sink, separate worker, stronger sandbox isolation, and external integration scopes. Temp subprocess is not an OS security boundary, so candidate generation is restricted to trusted transformations.

## Performance
One model call per incoming message, none for deterministic reviews; 12-second provider timeout, local fallback on errors. Logs record mode, latency and token usage when returned. Global lock and synchronous tests keep demo correctness simple at the cost of concurrent throughput. SQLite JSON is a pragmatic prototype tradeoff; migrate to Postgres + queue + optimistic versions at multi-user scale. Cost depends on configured model and prompt tokens; no unmeasured savings are claimed.
