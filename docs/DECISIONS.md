# Decision log

| ID | Considered | Chosen | Why / cost |
|---|---|---|---|
| D01 | Multi-agent framework vs orchestrator | One orchestrator + tools | Easier replay and policy enforcement; less parallel autonomy |
| D02 | LLM executes shell vs bounded tools | Allowlisted sandbox adapters | No arbitrary code execution; narrow coverage |
| D03 | Vector DB vs versioned documents | Topic retrieval + active versions | Four small docs; no embedding overhead; limited recall |
| D04 | Chat transcript vs structured memory | Facts, evidence, decisions, conflicts | Prevent silent overwrite; schema evolution required |
| D05 | Auto-deploy passing code vs review | Candidate diff + reviewer + retest | Test success is necessary, not sufficient; no production deploy |
| D06 | Assume AI solution vs clarify outcome | Baseline, target, users, alternatives | Business metric before implementation; adds useful dialogue |
| D07 | Retry forever vs bounded attempts | At most two injected candidate attempts | Preserves failure evidence and escalates; less exploration |
| D08 | PostgreSQL/queue vs SQLite | SQLite and process lock | Reproducible local setup; not multi-worker ready |
| D09 | Live integrations vs sandbox | Real local SQL/API/tests + simulated external artifacts | Reproducible and safe; external GitHub/Jira not implemented |
| D10 | Mock model as success vs explicit fallback | Optional real API + labeled offline heuristic | Evaluates deterministic behavior without credentials; live semantic quality remains unmeasured |
| D11 | Close on engineering delivery vs user verification | Separate delivery and verification | Avoid false closure; verification is human-reported in prototype |

## UI refresh: product-first, Apple-inspired
- Use system typography, neutral surfaces, restrained blue accents, responsive cards and a persistent theme preference rather than importing a frontend framework. This keeps the demo deployable as a single FastAPI application and avoids external font or CDN dependencies.
- Keep existing API contracts and role checks unchanged. Case overview counters derive from the actual case list; they are not sample metrics. Active excludes closed, duplicate and cases waiting for review.
- Retain a visible evidence ledger and lifecycle actions rather than hiding engineering evidence behind a marketing-only landing page.
- Browser checks: all five mandatory scenarios, dark mode, 390px viewport, mobile token entry, mobile investigation, and live counters passed using the in-process API bridge. No direct hosted deployment was tested.
