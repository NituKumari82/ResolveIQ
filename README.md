# ResolveIQ

### Autonomous AI Product & Engineering Agent

**From Ambiguity to Resolution.**

ResolveIQ is an agentic AI platform that bridges the gap between business and engineering teams by transforming ambiguous business problems into actionable, evidence-backed solutions.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker)
![AI](https://img.shields.io/badge/Agentic-AI-purple)
![Tests](https://img.shields.io/badge/Tests-12%2F12%20Passed-brightgreen)

---

## Application Preview

### Desktop Interface

![Desktop Preview](./ResolveIQ-Apple-Preview.png)

### Dark Mode

![Dark Mode](./ResolveIQ-Dark-Preview.png)

### Mobile Interface

<img src="./ResolveIQ-Mobile-Preview.png" width="300" alt="Mobile Preview">

## Demo Video

[Watch ResolveIQ in Action](./ResolveIQ-Apple-Demo.mp4)

---

## Problem Statement

Business teams frequently raise incomplete requests such as:

- The collection dashboard is showing incorrect numbers.
- Customers are not receiving WhatsApp messages.
- We need AI to improve agent productivity.
- Agents cannot call customers after 7 PM.

Such requests require repeated communication between product managers, developers, QA engineers and business stakeholders.

ResolveIQ reduces this manual dependency by introducing an intelligent agent capable of gathering requirements, investigating supported issues and managing their resolution lifecycle.

---

## Proposed Solution

ResolveIQ combines the responsibilities of a product manager, software engineer and QA engineer into a controlled AI-driven workflow.

Its core design principle is:

> AI proposes decisions, but evidence, permissions and test results govern execution.

The system does not simply generate tickets. It attempts supported investigations, validates proposed solutions and tracks issues until verification or escalation.

---

## Key Features

- Intelligent requirement gathering
- Contextual follow-up questions
- Dynamic request classification
- Autonomous sandbox bug investigation
- Evidence-based root cause analysis
- Candidate patch generation
- Automated regression testing
- Structured PRD generation
- Duplicate request detection
- Stakeholder conflict management
- Persistent conversation memory
- Human-in-the-loop approval
- Role-based access control
- Failure recovery and escalation
- Auditable decision history
- Responsive Apple-inspired UI
- Light and dark modes

---

## What Makes ResolveIQ Unique?

| Traditional AI Chatbot | ResolveIQ |
|---|---|
| Generates text responses | Executes supported workflows |
| Classifies requests once | Revisits decisions using evidence |
| Creates tickets immediately | Attempts resolution first |
| Suggests unverified fixes | Runs regression tests |
| Stores conversation history | Maintains persistent workflow state |
| Ignores conflicting requirements | Preserves conflicts for review |
| Ends after answering | Tracks verification and closure |

---

## System Architecture

```mermaid
flowchart TD
    A[Business User] --> B[Web Interface]
    B --> C[FastAPI Backend]
    C --> D[AI Orchestrator]
    D <--> E[LLM Planner]
    D <--> F[(SQLite Memory)]
    D --> G{Classification}
    G -->|Bug| H[Technical Investigation]
    G -->|Feature| I[Requirement Gathering]
    G -->|Operational| J[Policy Verification]
    H --> K[Logs, SQL, API and Source Code]
    K --> L[Candidate Patch]
    L --> M[Regression Tests]
    M -->|Passed| N[Human Approval]
    M -->|Failed| O[Recovery or Escalation]
    I --> P[Versioned PRD]
    P --> N
    J --> N
    N --> Q[Requester Verification]
    Q -->|Resolved| R[Close Case]
    Q -->|Unresolved| S[Reopen Case]
```

### Architecture Components

**AI Planning Layer**

Understands user intent, extracts facts, identifies missing information and proposes contextual questions.

**Workflow Orchestrator**

Controls state transitions, tool execution, approval requirements and failure recovery.

**Investigation Layer**

Uses authorized sandbox logs, APIs, database queries, source code and regression tests.

**Persistent Memory**

Stores conversations, evidence, decisions, classifications and workflow state using SQLite.

**Human Review Layer**

Provides controlled requester, reviewer and engineer workflows.

---

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI |
| AI Integration | OpenAI-compatible LLM |
| Database | SQLite |
| Agent Orchestration | Custom State Machine |
| API Server | Uvicorn |
| Testing | Pytest |
| API Documentation | Swagger UI |
| Containerization | Docker |
| Version Control | Git and GitHub |

---

## Getting Started

### Prerequisites

- Python 3.11+
- Git
- OpenAI API key (optional)

### Clone the Repository

```bash
git clone https://github.com/NituKumari82/ResolveIQ.git
cd ResolveIQ
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Application

```bash
python -m uvicorn app:app --reload
```

### Access Application

| Service | URL |
|---|---|
| Web Application | http://127.0.0.1:8000 |
| API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

The application supports an offline demonstration mode without an API key.

---

## Configure Live AI Integration

Generate an API key at:

https://platform.openai.com/api-keys

For Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your-api-key"
$env:OPENAI_MODEL="gpt-4.1-mini"
```

For Linux or macOS:

```bash
export OPENAI_API_KEY="your-api-key"
export OPENAI_MODEL="gpt-4.1-mini"
```

Restart the application after configuring the environment variables.

The system supports local fallback planning if the external AI provider fails.

Never commit API keys or credentials to GitHub.

Live LLM validation is pending.

---

## Mandatory Demonstration Scenarios

### Scenario 1: Ambiguous Bug

**Input:**

The collection dashboard is showing incorrect numbers.

**Expected Workflow:**

1. Classify the request as a bug.
2. Gather missing context.
3. Investigate technical evidence.
4. Reproduce the discrepancy.
5. Identify the root cause.
6. Generate a candidate patch.
7. Execute regression tests.
8. Request human approval.
9. Verify the resolution.

### Scenario 2: Ambiguous Product Requirement

**Input:**

We need AI to improve agent productivity.

**Expected Workflow:**

1. Identify affected users.
2. Understand business objectives.
3. Collect baseline performance metrics.
4. Explore alternative solutions.
5. Define acceptance criteria.
6. Generate a structured PRD.
7. Obtain stakeholder approval.

### Scenario 3: Incorrect Initial Classification

**Input:**

The system is not allowing agents to call customers after 7 PM. Please fix this.

**Expected Workflow:**

1. Investigate the reported issue.
2. Retrieve relevant business policies.
3. Identify the intentional compliance restriction.
4. Revise the initial classification.
5. Prevent unnecessary code changes.

### Scenario 4: Conflicting Requirements

Two stakeholders provide contradictory requirements.

**Expected Workflow:**

1. Detect conflicting information.
2. Preserve both requirements.
3. Maintain previous decision history.
4. Request stakeholder review.
5. Update the requirement after approval.

### Scenario 5: Failed Autonomous Resolution

Enable the Inject Failed Repair option before starting a dashboard investigation.

**Expected Workflow:**

1. Generate a candidate repair.
2. Execute regression tests.
3. Detect test failures.
4. Record failure evidence.
5. Attempt supported recovery.
6. Escalate the unresolved issue.
7. Prevent unsafe modifications.

---

## Testing and Evaluation

Run automated tests:

```bash
python -m pytest -v
```

### Recorded Evaluation Results

| Metric | Result |
|---|---|
| Automated Integration Tests | 12/12 Passed |
| Mandatory Browser Scenarios | 5/5 Exercised |
| Offline Intent Classification Accuracy | 76.5% |
| Offline Macro F1 Score | 0.757 |
| Benchmark Samples | 17 |
| Correct Predictions | 13 |

### Testing Coverage

- Intent classification
- Requirement gathering
- Persistent memory
- Bug investigation
- Regression testing
- Human approval
- Role permissions
- Conflict resolution
- Duplicate detection
- Failure recovery
- Issue reopening
- AI provider fallback

The classification benchmark uses a small developer-authored dataset. These results do not represent general-purpose LLM accuracy.

See [Evaluation Documentation](./docs/EVALUATION.md) for details.

---

## Security and Controlled Autonomy

ResolveIQ follows a safety-first architecture.

| Role | Responsibility |
|---|---|
| Requester | Reports issues and verifies resolutions |
| Reviewer | Approves proposals and resolves conflicts |
| Engineer | Handles escalated technical workflows |

### Safety Mechanisms

- Backend-enforced role permissions
- Human approval requirements
- Isolated candidate patch testing
- Controlled investigation tools
- Persistent audit history
- Failure detection and escalation
- No unauthorized production modifications
- AI provider fallback

The current demo-role mechanism demonstrates authorization workflows but is not production-grade authentication.

---

## Deployment

### Docker

Build the Docker image:

```bash
docker build -t resolveiq .
```

Run the container:

```bash
docker run --rm -p 127.0.0.1:8000:8000 -v resolveiq-data:/data resolveiq
```

### Render

Create a Python Web Service on Render and connect this GitHub repository.

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
python -m uvicorn app:app --host 0.0.0.0 --port $PORT
```

Health check path:

```text
/health
```

Cloud deployment is currently pending.

Render's free-tier filesystem is ephemeral. Persistent storage is required for durable case history across restarts.

---

## Project Structure

```text
ResolveIQ/
|
|-- app.py
|-- engine.py
|-- static/
|   |-- index.html
|-- sandbox/
|-- tests/
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- DECISIONS.md
|   |-- DEMO.md
|   |-- EVALUATION.md
|   |-- INTERVIEW.md
|   |-- LIMITATIONS.md
|-- requirements.txt
|-- Dockerfile
|-- .gitignore
|-- README.md
```

---

## Engineering Decisions

| Decision | Reason |
|---|---|
| Single orchestrator | Predictable execution and easier debugging |
| FastAPI | Lightweight asynchronous API framework |
| SQLite | Simple persistent storage for the prototype |
| State machine | Explicit workflow transitions |
| Human approval | Prevent unauthorized decisions |
| Sandbox execution | Safe and reproducible bug investigation |
| Local AI fallback | Reliability during provider failures |
| Vanilla JavaScript | Lightweight frontend with minimal dependencies |

See [Architecture](./docs/ARCHITECTURE.md) and [Decision Log](./docs/DECISIONS.md).

---

## Known Limitations

- Autonomous code repair is restricted to the sample sandbox application.
- Real GitHub pull request and Jira integrations are not implemented.
- Production-grade authentication is not implemented.
- Live LLM accuracy has not yet been independently measured.
- External production systems are not connected.
- Cloud deployment remains pending.
- The offline classification benchmark is limited in size.

---

## Future Enhancements

- GitHub and Jira integrations
- Production authentication and authorization
- PostgreSQL and vector-based knowledge retrieval
- Advanced semantic duplicate detection
- Real-time production monitoring integrations
- Broader autonomous investigation tools
- AI cost and latency monitoring
- Expanded evaluation datasets
- CI/CD automation
- Organization-specific knowledge management

---

## Documentation

- [System Architecture](./docs/ARCHITECTURE.md)
- [Engineering Decision Log](./docs/DECISIONS.md)
- [Demonstration Guide](./docs/DEMO.md)
- [Evaluation Report](./docs/EVALUATION.md)
- [Known Limitations](./docs/LIMITATIONS.md)

---

## Conclusion

ResolveIQ demonstrates how agentic AI can transform ambiguous business problems into structured, evidence-backed engineering and product workflows.

The project emphasizes controlled autonomy, explainability, persistent memory, self-correction and human accountability.

Rather than replacing engineering judgment, ResolveIQ aims to reduce repetitive investigation and communication while preserving safety and ownership.

---

**ResolveIQ — Intelligent Investigation. Controlled Autonomy. Accountable Resolution.**
