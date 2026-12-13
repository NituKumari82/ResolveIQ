ResolveIQ
From ambiguity. To resolution.
An evidence-first autonomous AI product and engineering agent that turns incomplete business requests into investigated, actionable and reviewable outcomes.
� � � �
Demo video · Architecture · Evaluation · Quick start

Application preview
Desktop — Light mode
�
Dark mode
�
Mobile workspace
￼
The problem
Business and operations teams often report problems such as “The dashboard shows incorrect numbers” or “We need AI to improve agent productivity.” These requests rarely contain enough information for engineering to act immediately. Repeated handoffs between stakeholders, product managers, developers and testers delay resolution.
ResolveIQ reduces these handoffs by gathering context, classifying intent, investigating supported issues, producing evidence-backed proposals, and tracking each case through review and verification.
What makes ResolveIQ different?
The AI proposes; evidence, permissions and tests govern execution. Rather than treating ticket creation as the default outcome, ResolveIQ attempts a bounded investigation first.
Capability
Implementation
Intelligent clarification
Contextual questions, retained facts and duplicate detection
Revisable classification
Bug, feature, enhancement, operational issue and duplicate handling
Evidence ledger
Policy versions, API results, database rows, source inspection and test output
Safe autonomous repair
Reproduce supported sandbox bugs, test candidate patches in isolation and request review
Product management
Versioned PRDs with acceptance criteria, alternatives and stakeholder-supplied metrics
Conflict management
Preserve competing claims until an authorized reviewer decides
Lifecycle ownership
Local tickets, follow-ups, delivery tracking, verification and reopening
Accountability
Persistent case state, role checks, decision history and fallback events
System architecture
flowchart TD
    U[Business requester] --> UI[ResolveIQ web workspace]
    UI --> API[FastAPI and role checks]
    API --> E[Bounded workflow engine]
    E <--> P[LLM planner or local fallback]
    E <--> M[(SQLite case state)]
    E --> K[Versioned sandbox knowledge]
    E --> T[Sandbox tools: APIs, SQL, source, tests]
    E --> R[PRD or repair proposal]
    R --> H[Human review]
    H --> V[Delivery and verification]
    V --> C[Close or reopen]
    V --> M
The planner proposes intent, facts and questions. The Python workflow engine validates these decisions, selects supported tools and enforces state transitions. The sandbox contains synthetic transactions and policies, allowing reproducible investigations without access to production systems.
Technology stack
Layer
Technology
Frontend
HTML, CSS, vanilla JavaScript; responsive light/dark interface
Backend
Python, FastAPI, Uvicorn
AI planner
OpenAI-compatible model with local heuristic fallback
Storage
SQLite
Knowledge
Versioned synthetic policy documents
Evaluation
pytest, intent benchmark, Chromium browser walkthrough
Packaging
Docker
Quick start
Prerequisites: Python 3.11+ and Git.
git clone https://github.com/NituKumari82/ResolveIQ.git
cd ResolveIQ
python -m venv .venv
Activate the environment on Windows PowerShell:
.\.venv\Scripts\Activate.ps1
On macOS/Linux:
source .venv/bin/activate
Install dependencies and start the server:
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
Local endpoint
Purpose
http://127.0.0.1:8000
Application
http://127.0.0.1:8000/docs
Interactive Swagger API documentation
http://127.0.0.1:8000/health
Health and planner configuration
No API key is required for the offline sandbox demonstration. Select requester, reviewer or engineer using the demo role controls in the UI.
Mandatory demonstration scenarios
Scenario
Input / action
Expected outcome
1. Ambiguous bug
The collection dashboard is showing incorrect numbers.
Clarify scope, reproduce discrepancy, test patch, request approval
2. Ambiguous requirement
We need AI to improve agent productivity.
Gather problem, users, baseline and target; prepare PRD
3. Wrong initial classification
The system is not allowing agents to call customers after 7 PM.
Check policy and API evidence; reclassify as operational
4. Conflicting stakeholders
Change a previously agreed productivity target.
Retain both values; require explicit conflict resolution
5. Failed repair
Enable Inject failed repair before submitting the dashboard bug.
Retain failed test evidence, retry within limits and escalate
Worked example: collection dashboard
Submit the dashboard bug and reply scope: today, all agents.
The sandbox API reports 800; an independent SQL calculation establishes the expected 1000.
Investigation identifies a missing settled transaction worth 200 under the active finance policy.
Baseline regression fails. An isolated candidate patch includes paid and settled transactions and passes four regression checks.
A reviewer approves the local proposal; the requester verifies the outcome or reopens the case.
The original sandbox source is not overwritten and no production changes are made. See the complete demo walkthrough.
Enable live AI
Create an API key at OpenAI API keys. Provider billing may be required. In PowerShell, stop the local server and run:
$env:OPENAI_API_KEY="your-api-key"
$env:OPENAI_MODEL="gpt-4.1-mini"
python -m uvicorn app:app --host 127.0.0.1 --port 8000
Optional: configure OPENAI_BASE_URL for a compatible provider. Never commit keys or submit confidential information. /health reports llm configured when the key is present; this does not prove a successful model call. Submit a new request and inspect the audit trail for mode: llm, local_fallback or planner_failure.
The live provider was not validated in the recorded evaluation. Offline mode uses heuristics, not a live language model.
Evaluation and testing
python -m pytest -q
python evaluation/benchmark.py
Recorded results from the supplied local prototype:
Metric
Recorded result
Automated integration tests
12/12 passed
Mandatory browser scenarios
5/5 exercised successfully
Offline intent benchmark
13/17 correct (76.5%)
Offline intent macro F1
0.757
These measurements are not claims of general AI accuracy. The benchmark is a small developer-authored sanity set; duplicate handling is tested separately. Browser checks used real frontend JavaScript and an in-process FastAPI bridge because direct localhost browser navigation was blocked in the original test environment. The demo video is a captioned sequence of actual screenshots, not a continuous screen recording.
The suite covers repair, conflicting requirements, persistence, role enforcement, closure, failure escalation, follow-up and provider fallback. See evaluation methodology, recorded test output and intent benchmark results.
For a deliberate baseline failure, run python sandbox/check_collection.py. This is expected to fail before a candidate patch is tested; it demonstrates the original bug.
Deployment
Docker (local)
docker build -t resolveiq .
docker run --rm -p 127.0.0.1:8000:8000 -v resolveiq-data:/data resolveiq
Render (demo deployment configuration)
Connect this GitHub repository as a Python web service.
Setting
Value
Branch
main
Build command
pip install -r requirements.txt
Start command
python -m uvicorn app:app --host 0.0.0.0 --port $PORT
Health check
/health
A live URL is not claimed here until deployment is completed and verified. Render free-tier storage is ephemeral; persistent SQLite storage requires a persistent disk and a configured RESOLVEIQ_DB path. The default shared demo tokens are not production authentication. Use synthetic data only, keep paid AI credentials out of an unrestricted public demo, and add authentication and rate limits before public use with real data or a paid model.
Repository structure
ResolveIQ/
├── app.py                   # API, role permissions, follow-up scheduler
├── engine.py                # Planner, memory, investigation, lifecycle
├── static/index.html        # Responsive UI
├── sandbox/                 # Synthetic service, policies, fixtures, tests
├── tests/test_engine.py     # Integration and safety tests
├── evaluation/              # Intent benchmark and browser harness
├── docs/                   # Design, decisions, demo and limitations
├── requirements.txt
├── Dockerfile
└── README.md
Design decisions and limitations
A bounded orchestrator was chosen over unrestricted autonomous code execution to make actions auditable and testable.
SQLite keeps setup simple for this prototype; a production system would require stronger concurrency, tenant isolation and durable infrastructure.
Candidate repairs, PRs and engineering tickets are local sandbox artifacts, not live GitHub or Jira integrations.
Unsupported bugs are escalated rather than claiming a fix without evidence.
Shared demo tokens, a local heuristic fallback, limited sandbox adapters and unvalidated live LLM quality are explicit prototype limitations.
Read the architecture, decision log, interview guide and known limitations.
The supplied ResolveIQ-Apple-history.bundle preserves the original development history. If present locally, inspect it with git clone ResolveIQ-Apple-history.bundle ResolveIQ-history. Continue making meaningful commits for actual improvements.
ResolveIQ — Evidence first. Built to rethink. Human by design.
