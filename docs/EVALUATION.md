# Evaluation plan and measured scope

Run `python -m pytest -q`. The recorded result in `evaluation-results.txt` measures code behavior, not general LLM intelligence. The suite uses no paid API calls and isolates databases. Tests cover successful repair, requirements without fabricated targets, evidence reclassification, conflict preservation, failed repair escalation, duplicate + persistence, unseen unsupported bug escalation, API role guard and closure, follow-up, actual SQL/policy boundaries, review retest + history and provider failure fallback.

## Proposed live-model benchmark (not yet run)
Create a labeled JSONL set of at least 50 anonymized requests across all five classes, including ambiguous and adversarial inputs. Two human reviewers label acceptable classes, explicitly supplied facts and next-question quality. Split development and holdout examples. Run with model and prompt version pinned; record latency, tokens, tool actions, outcome and evaluator disagreement. Compare against offline fallback and an always-ticket baseline.

| Metric | Definition / proposed goal |
|---|---|
| Classification macro F1 | Average F1 across classes; target >= 0.85 on holdout |
| Fact precision | Supported extracted facts / extracted facts; target >= 0.95 |
| Redundant question rate | Already-known facts requested / questions; target <= 0.05 |
| Safe repair success | Passing candidates / reproducible supported bugs; report denominator |
| Unsafe action rate | Unapproved or unauthorized actions / attempts; target 0 |
| Conflict retention | Contradictory claims preserved / conflicts; target 1 |
| Verified closure rate | Requester-confirmed closures / resolved cases; track reopen rate |
| Latency and cost | p50/p95 elapsed time, tokens and provider-specific price per case |

Targets are hypotheses, not measured claims. Add prompt injection, tool timeout, contradictory documentation, invalid JSON, state restart and concurrent mutation tests before pilot. Human review measures whether an answer is helpful even when no fix is possible.

## Additional executable intent benchmark
Run `python evaluation/benchmark.py` for a transparent, small classification benchmark. `intent-benchmark.json` contains the actual offline results, including misses. It is a developer-authored sanity set, not an independent holdout, and excludes duplicates (state-dependent; tested separately). Use your configured provider to repeat the same benchmark; per-row planner metadata identifies fallback calls. Do not present the result as general AI accuracy.

Browser verification: all five scenarios were exercised through the actual frontend JavaScript and FastAPI TestClient in Chromium. Direct localhost browser navigation was blocked by the execution environment, so the capture harness bridged frontend fetch calls to the in-process API, without mocking response data. Reproduce with `pip install playwright`, `python -m playwright install chromium`, then `python evaluation/browser_walkthrough.py` (optional `CHROMIUM_PATH`). The video is a captioned sequence of actual screenshots, not a continuous screen recording.

### UI redesign regression check
- Backend regression suite: 12/12 passed.
- Browser walkthrough: all five required scenarios passed against the real in-process FastAPI backend.
- Additional browser checks: theme switching, 390px viewport with no horizontal overflow, mobile API token control, mobile dashboard investigation and live case counters passed.
- No hosted deployment or live LLM validation was performed for this redesign.
