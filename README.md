# ResolveIQ
**Evidence-first autonomous AI product & engineering agent**

A take-home prototype that owns ambiguous requests from clarification to verified closure. It uses a model to propose intent, facts and questions, while a bounded Python engine enforces permissions, evidence and test gates. The included synthetic sandbox is runnable without credentials. Never connect it to production as-is.

## Run locally
Python 3.11+ and Git recommended. From this directory:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000 (UI) or http://127.0.0.1:8000/docs (Swagger). Demo roles are selected in the UI. The API accepts `Authorization: Bearer demo-requester`, `demo-reviewer`, or `demo-engineer`.

### Enable live AI (recommended before interview)
PowerShell: `$env:OPENAI_API_KEY="your-key"`; bash: `export OPENAI_API_KEY=...`. Optionally set `OPENAI_MODEL` (default `gpt-4.1-mini`) and `OPENAI_BASE_URL` for an OpenAI-compatible endpoint. Restart server. Requests are sent to the configured provider; do not submit confidential data. Without a key, the UI explicitly reports local fallback. The live provider was not exercised in this submission; test your key yourself.

### Docker
`docker build -t resolveiq .` then `docker run --rm -p 127.0.0.1:8000:8000 -v resolveiq-data:/data resolveiq`. Add `-e OPENAI_API_KEY` before the image name if configured in your shell. The default demo is for local evaluation only.

### Evaluate
`python -m pytest -q` runs the offline integration suite with isolated temporary databases. See `docs/evaluation-results.txt` for the actual run. `python sandbox/check_collection.py` intentionally fails on the baseline bug: the agent fixes a copy, not the original. Open the UI evidence ledger to see that failing test and the passing candidate.

### Demo
Follow [demo script](docs/DEMO.md). [Architecture](docs/ARCHITECTURE.md), [decision log](docs/DECISIONS.md), [interview guide](docs/INTERVIEW.md), [evaluation](docs/EVALUATION.md) and [limitations](docs/LIMITATIONS.md) explain the design. A separate video shows the actual local application. The Git history is supplied in `ResolveIQ-history.bundle` alongside the source archive; clone it with `git clone ResolveIQ-history.bundle ResolveIQ-history`.

## Project structure
- `app.py`: HTTP API, role checks, background follow-up loop.
- `engine.py`: intent proposals, state, questions, conflicts, evidence, repairs, PRD and lifecycle.
- `sandbox/`: synthetic application, SQL fixtures, versioned policies and regression tests.
- `static/index.html`: interactive reviewer/requester/engineer workspace.
- `tests/`: executable evaluation cases.
- `docs/`: decisions, architecture, setup/demo and limitations.

**Submission boundary:** local sandbox repair proposal and ticket are functional internal artifacts, not external GitHub/Jira objects; no real organization data or production changes. No live cloud URL is claimed. See limitations for the rest.

Optional intent benchmark: `python evaluation/benchmark.py` (actual offline results: `docs/intent-benchmark.json`). Browser walkthrough harness: `evaluation/browser_walkthrough.py`; instructions in the evaluation doc.

### UI experience
The Apple-inspired workspace includes a responsive layout, live case counts, a persistent light/dark theme, and accessible focus states. Use Ctrl/Command+Enter to submit a request or reply. The redesign preserves existing API behavior and permissions.
