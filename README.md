# ResolveIQ

### Autonomous AI Product & Engineering Agent

**From Ambiguity to Resolution.**

ResolveIQ is an evidence-first agentic AI platform that bridges the gap between business, product and engineering teams by transforming ambiguous business problems into actionable, validated solutions.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker)
![AI](https://img.shields.io/badge/Agentic-AI-purple)
![Tests](https://img.shields.io/badge/Recorded_Tests-12%2F12-brightgreen)
![Deployment](https://img.shields.io/badge/Hosted_on-Render-black?logo=render)

---

## Live Demo

[![Launch ResolveIQ](https://img.shields.io/badge/Live_Demo-Launch_ResolveIQ-0071E3?style=for-the-badge)](https://resolveiq-trs7.onrender.com)

| Resource | Link |
|---|---|
| Live Application | [Launch ResolveIQ](https://resolveiq-trs7.onrender.com) |
| Source Code | [GitHub Repository](https://github.com/NituKumari82/ResolveIQ) |
| API Documentation | [Swagger UI](https://resolveiq-trs7.onrender.com/docs) |
| Health Check | [API Health](https://resolveiq-trs7.onrender.com/health) |
| Demo Video | [Watch Demonstration](./ResolveIQ-Apple-Demo.mp4) |

> The application is hosted on Render. The initial request may take longer due to free-tier cold starts. Hosted end-to-end testing and live LLM validation are pending.

---

## Application Preview

### Desktop Interface

![ResolveIQ Desktop](./ResolveIQ-Apple-Preview.png)

### Dark Mode

![ResolveIQ Dark Mode](./ResolveIQ-Dark-Preview.png)

### Mobile Interface

<img src="./ResolveIQ-Mobile-Preview.png" width="320" alt="ResolveIQ Mobile Interface">

---

## Problem Statement

In fast-growing organizations, business and operations teams frequently raise incomplete or ambiguous requests such as:

- The collection dashboard is showing incorrect numbers.
- Customers are not receiving WhatsApp messages.
- The dialer is very slow.
- We need AI to improve agent productivity.
- We need an option to download reports.

These requests require multiple interactions between business stakeholders, product managers, developers and QA engineers.

This results in delayed resolutions, incomplete requirements, repetitive communication and unnecessary engineering dependencies.

ResolveIQ addresses this problem by introducing an AI-driven platform that takes ownership of a request from initial reporting to investigation, approval and resolution.

---

## Proposed Solution

ResolveIQ combines the responsibilities of a product manager, software engineer and QA engineer into a controlled autonomous workflow.

The fundamental design principle is:

> AI proposes decisions, but evidence, permissions and test results govern execution.

Instead of immediately creating tickets, the system attempts supported investigations, validates proposed solutions and tracks issues until verification or escalation.

---

## Key Features

- Intelligent requirement gathering
- Contextual follow-up questions
- Dynamic intent classification
- Evidence-based root cause analysis
- Autonomous sandbox bug investigation
- Candidate patch generation
- Automated regression testing
- Structured and versioned PRD generation
- Duplicate request detection
- Stakeholder conflict management
- Persistent conversation memory
- Human-in-the-loop approval
- Role-based access control
- Failure recovery and escalation
- Auditable decision history
- Responsive Apple-inspired interface
- Light and dark modes
- Optional live LLM integration
- Offline planning fallback

---

## What Makes ResolveIQ Unique?

| Traditional AI Assistant | ResolveIQ |
|---|---|
| Generates text responses | Executes supported investigation workflows |
| Classifies requests once | Revisits classifications using evidence |
| Creates tickets immediately | Attempts resolution before escalation |
| Suggests unverified solutions | Validates candidate fixes through tests |
| Stores chat history | Maintains persistent workflow state |
| May overwrite conflicting information | Preserves contradictory requirements |
| Ends after providing an answer | Tracks verification and closure |

### Evidence-First Intelligence

The agent gathers technical evidence before proposing a resolution.

### Self-Correcting Decisions

Initial classifications can be revised when new evidence contradicts previous assumptions.

### Controlled Autonomy

The agent operates within authorized sandbox boundaries and cannot make unauthorized production changes.

### Human Accountability

Sensitive actions require appropriate permissions and human approval.

---

## System Architecture

```mermaid
flowchart TD
    A[Business User] --> B[ResolveIQ Web Interface]
    B --> C[FastAPI Backend]
    C --> D[AI Workflow Orchestrator]

    D <--> E[LLM Planner or Local Fallback]
    D <--> F[(SQLite Persistent Memory)]
    D --> G[Knowledge and Policy Layer]

    D --> H{Request Classification}

    H -->|Bug| I[Technical Investigation]
    H -->|Feature or Enhancement| J[Requirement Gathering]
    H -->|Operational| K[Policy Verification]
    H -->|Duplicate| L[Existing Case Retrieval]

    I --> M[Logs, APIs, SQL and Source Code]
    M --> N[Candidate Patch]
    N --> O[Regression Testing]

    O -->|Passed| P[Human Approval]
    O -->|Failed| Q[Recovery or Escalation]

    J --> R[Versioned PRD]
    R --> P
    K --> P
    L --> S[Existing Case Tracking]

    P --> T[Requester Verification]
    T -->|Resolved| U[Close Case]
    T -->|Unresolved| V[Reopen Case]
```

---

## Architecture Components

### 1. AI Planning Layer

Responsible for understanding natural language, extracting facts, identifying missing information and proposing contextual questions.

### 2. Workflow Orchestrator

Manages case states, tool execution, approval requirements, decision validation and failure recovery.

### 3. Investigation Layer

Provides controlled access to sandbox resources:

- Application logs
- REST APIs
- SQL queries
- Source code
- Regression tests
- Business policies

### 4. Persistent Memory Layer

Uses SQLite to store conversations, classifications, evidence, decisions and workflow states.

### 5. Human Review Layer

Enforces requester, reviewer and engineer permissions for sensitive workflow transitions.

---

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI |
| AI Integration | OpenAI-compatible LLM |
| Offline Planning | Local Heuristic Fallback |
| Database | SQLite |
| Agent Orchestration | Custom State Machine |
| API Server | Uvicorn |
| Automated Testing | Pytest |
| Browser Testing | Chromium |
| API Documentation | Swagger UI |
| Containerization | Docker |
| Deployment | Render |
| Version Control | Git and GitHub |

---

## Getting Started

### Prerequisites

- Python 3.11 or above
- Git
- VS Code or any preferred IDE
- OpenAI API key (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/NituKumari82/ResolveIQ.git
cd ResolveIQ
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Start the Application

```bash
python -m uvicorn app:app --reload
```

### Step 6: Access the Application

| Service | URL |
|---|---|
| Web Application | http://127.0.0.1:8000 |
| API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

The application supports offline demonstration mode without an API key.

---

## Live AI Integration

ResolveIQ supports optional OpenAI-compatible LLM integration for intent analysis and contextual planning.

Generate an API key at:

https://platform.openai.com/api-keys

### Windows PowerShell

```powershell
$env:OPENAI_API_KEY="your-api-key"
$env:OPENAI_MODEL="gpt-4.1-mini"
```

### Linux or macOS

```bash
export OPENAI_API_KEY="your-api-key"
export OPENAI_MODEL="gpt-4.1-mini"
```

Restart the application:

```bash
python -m uvicorn app:app --reload
```

### AI Provider Failure Handling

If the external AI provider fails or returns an invalid response, the system supports local fallback planning.

The audit trail distinguishes:

- `mode: llm` — Accepted live LLM response.
- `mode: local_fallback` — Local heuristic planning.
- `planner_failure` — AI provider or planner failure.

Never commit API keys or credentials to GitHub.

Live LLM validation and independent model evaluation remain pending.

---

## Mandatory Demonstration Scenarios

### Scenario 1: Ambiguous Bug

**Input:**

The collection dashboard is showing incorrect numbers.

**Workflow:**

1. Classify the request as a bug.
2. Gather missing business context.
3. Investigate API logs and database records.
4. Reproduce the discrepancy.
5. Identify the root cause.
6. Generate a candidate patch.
7. Execute regression tests.
8. Request human approval.
9. Verify the resolution.

### Scenario 2: Ambiguous Product Requirement

**Input:**

We need AI to improve agent productivity.

**Workflow:**

1. Identify affected users.
2. Understand business objectives.
3. Collect baseline productivity metrics.
4. Explore alternative solutions.
5. Define measurable acceptance criteria.
6. Generate a structured PRD.
7. Obtain stakeholder approval.

### Scenario 3: Incorrect Initial Classification

**Input:**

The system is not allowing agents to call customers after 7 PM. Please fix this.

**Workflow:**

1. Investigate the reported issue.
2. Retrieve relevant sandbox business policies.
3. Identify the intentional compliance restriction.
4. Revise the initial classification.
5. Prevent unnecessary code changes.

### Scenario 4: Conflicting Requirements

Two stakeholders provide contradictory requirements or productivity targets.

**Workflow:**

1. Detect conflicting information.
2. Preserve both requirements.
3. Maintain the previous decision history.
4. Request stakeholder review.
5. Update the requirement after conflict resolution.

### Scenario 5: Failed Autonomous Resolution

Enable the Inject Failed Repair option before starting a dashboard investigation.

**Workflow:**

1. Generate a candidate repair.
2. Execute regression tests.
3. Detect test failures.
4. Record failure evidence.
5. Attempt supported recovery.
6. Escalate unresolved issues.
7. Prevent unsafe modifications.

---

## Example: Autonomous Dashboard Investigation

The sandbox application contains a collection calculation discrepancy.

| Investigation Evidence | Result |
|---|---|
| Dashboard Collection Amount | 800 |
| Independent SQL Calculation | 1000 |
| Missing Transaction Amount | 200 |
| Identified Root Cause | Settled transactions excluded |
| Candidate Solution | Include paid and settled transactions |
| Regression Validation | Four sandbox checks passed |
| Next Action | Human approval |

The proposed patch is evaluated in an isolated environment. The original sandbox source and production systems remain unchanged.

---

## Testing and Evaluation

Run automated integration tests:

```bash
python -m pytest -v
```

Run the intent classification benchmark:

```bash
python evaluation/benchmark.py
```

### Recorded Evaluation Results

| Evaluation Metric | Result |
|---|---|
| Automated Integration Tests | 12/12 Passed |
| Mandatory Browser Scenarios | 5/5 Exercised |
| Offline Intent Classification Accuracy | 76.5% |
| Offline Classification Macro F1 | 0.757 |
| Benchmark Samples | 17 |
| Correct Predictions | 13 |

### Testing Coverage

- Intent classification
- Requirement gathering
- Persistent memory
- Bug investigation
- Candidate patch validation
- Regression testing
- Human approval
- Role permissions
- Conflict preservation
- Duplicate detection
- Failure recovery
- Issue reopening
- AI provider fallback

The benchmark uses a small developer-authored dataset and does not establish general-purpose LLM accuracy.

Live LLM evaluation and hosted end-to-end workflow testing are pending.

See [Evaluation Documentation](./docs/EVALUATION.md) for detailed methodology and results.

---

## Security and Controlled Autonomy

ResolveIQ follows a safety-first architecture.

### Role-Based Access Control

| Role | Responsibility |
|---|---|
| Requester | Reports problems and verifies resolutions |
| Reviewer | Reviews proposals and resolves conflicts |
| Engineer | Handles escalated engineering workflows |

### Safety Mechanisms

- Backend-enforced role permissions
- Human approval requirements
- Isolated candidate patch testing
- Controlled investigation tools
- Persistent audit history
- Failure detection and escalation
- No unauthorized production modifications
- AI provider fallback

The current demo-role mechanism illustrates authorization workflows but is not production-grade authentication.

---

## Deployment

### Render Cloud Deployment

The application is hosted on Render.

**Live URL:** https://resolveiq-trs7.onrender.com

| Configuration | Value |
|---|---|
| Platform | Render |
| Service Type | Web Service |
| Runtime | Python |
| Branch | main |
| Build Command | pip install -r requirements.txt |
| Health Check | /health |

Start command:

```bash
python -m uvicorn app:app --host 0.0.0.0 --port $PORT
```

Render's free-tier filesystem is ephemeral. Persistent storage is required to preserve case history across restarts and redeployments.

The public demonstration should use synthetic data and offline planning until production authentication and rate limiting are implemented.

### Docker Deployment

Build the Docker image:

```bash
docker build -t resolveiq .
```

Run the Docker container:

```bash
docker run --rm -p 127.0.0.1:8000:8000 -v resolveiq-data:/data resolveiq
```

---

## Project Structure

```text
ResolveIQ/
|
|-- app.py
|-- engine.py
|
|-- static/
|   |-- index.html
|
|-- sandbox/
|-- tests/
|-- evaluation/
|
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- DECISIONS.md
|   |-- DEMO.md
|   |-- EVALUATION.md
|   |-- INTERVIEW.md
|   |-- LIMITATIONS.md
|
|-- ResolveIQ-Apple-Preview.png
|-- ResolveIQ-Dark-Preview.png
|-- ResolveIQ-Mobile-Preview.png
|-- ResolveIQ-Apple-Demo.mp4
|-- requirements.txt
|-- Dockerfile
|-- .gitignore
|-- README.md
```

---

## Engineering Decisions and Trade-offs

| Architectural Decision | Reason |
|---|---|
| Single Orchestrator | Predictable execution and easier debugging |
| FastAPI | Lightweight and maintainable API framework |
| SQLite | Simple persistent storage for the prototype |
| State Machine | Explicit and controlled workflow transitions |
| Human Approval | Prevent unauthorized sensitive actions |
| Sandbox Execution | Safe and reproducible bug investigation |
| Local AI Fallback | Reliability during AI provider failures |
| Vanilla JavaScript | Minimal frontend dependencies |
| Render | Accessible cloud-based demonstration |
| Docker | Reproducible application packaging |

See the [Engineering Decision Log](./docs/DECISIONS.md) for additional architectural trade-offs.

---

## Known Limitations

- Autonomous repair is restricted to supported sample sandbox bugs.
- Repair uses predefined sandbox candidates rather than unrestricted AI-generated code execution.
- GitHub pull request and Jira integrations are currently local review artifacts.
- Production-grade authentication is not implemented.
- External production systems are not connected.
- Live LLM accuracy has not yet been independently measured.
- Free-tier cloud storage is not permanently durable.
- The offline classification benchmark is limited in size.

---

## Future Enhancements

- GitHub and Jira integrations
- Production authentication and authorization
- PostgreSQL-based persistent storage
- Vector-based organizational knowledge retrieval
- Advanced semantic duplicate detection
- Real-time production monitoring
- Broader autonomous investigation tools
- AI cost and latency monitoring
- Expanded evaluation datasets
- CI/CD automation
- Multi-tenant organization support
- Real-time stakeholder notifications

---

## Documentation

| Document | Description |
|---|---|
| [Architecture](./docs/ARCHITECTURE.md) | System architecture and data flow |
| [Decision Log](./docs/DECISIONS.md) | Engineering decisions and trade-offs |
| [Demo Guide](./docs/DEMO.md) | Mandatory demonstration walkthrough |
| [Evaluation](./docs/EVALUATION.md) | Testing methodology and results |
| [Limitations](./docs/LIMITATIONS.md) | Known limitations and unresolved work |
| [Interview Guide](./docs/INTERVIEW.md) | Technical implementation concepts |

---

## Conclusion

ResolveIQ demonstrates how agentic AI can transform ambiguous business problems into structured, evidence-backed engineering and product workflows.

The platform emphasizes controlled autonomy, explainability, persistent memory, self-correction and human accountability.

Rather than replacing engineering judgment, ResolveIQ aims to reduce repetitive investigations and communication while preserving safety, transparency and ownership.

---

**ResolveIQ — Evidence First. Built to Rethink. Human by Design.**
