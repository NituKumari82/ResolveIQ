# Demonstration script
Start fresh with a new DB (`RESOLVEIQ_DB` points to a new path), open the UI, use requester role. All amounts, users, policies and metrics are synthetic examples.

## 1. Ambiguous dashboard bug
1. Select **Dashboard bug**, then **Start investigation**. Agent asks scope.
2. Send `scope: today, all agents`. Open evidence entries: active finance policy v2, superseded v1, database rows, reproduction, baseline tests, candidate tests.
3. Actual 800; independently computed expected 1000; source excludes settled 200. Baseline fails; patch includes paid + settled and passes four regression tests.
4. Show local review proposal, switch to reviewer, Approve. Fresh candidate test appears. Switch to requester, Resolved (or Still broken to demonstrate reopen). Original source remains unchanged.

## 2. Ambiguous productivity requirement
Select Productivity; start. Send `problem: manual call notes take too long` and observe next question. Send `users: call agents; baseline: 5 minutes per call; target: 3 minutes per call`. Open PRD. Metrics are user-provided, not inferred; alternatives include process improvement and AI pilot. Reviewer approves; engineering ticket appears. Engineer marks delivered; requester confirms or reopens. For scenario 4, resolve conflicts before approval instead.

## 3. Incorrect classification
Select Compliance; start. Initially bug; send `scope: India agents`. Show bug -> operational transition, actual 403 reproduction, policy and configuration. No policy override. Reviewer can approve explanation, not an exception.

## 4. Conflicting stakeholders
Return to productivity case while awaiting approval. Change to reviewer (representing second stakeholder); send `target: 1 minute per call`. Open conflict: current target 3 remains, proposed 1 pending. Reviewer chooses Accept proposed or Keep existing. Show PRD version history and explicit audit entry. No automatic overwrite.

## 5. Failed autonomous resolution
Select Failed repair (injection checkbox enabled), start, send `scope: today`. Two candidate tests fail, evidence retains both attempts, status escalated and ticket contains evidence IDs. No candidate approved. Explain that failure injection is a deterministic test mechanism, not a model randomly failing.

## Extra live probes
- Submit identical active request twice to observe duplicate link (before closing it).
- Submit `The dialer is slow`; provide `expected: 1 second; actual: 15 seconds; scope: all users`. No adapter -> honest escalation.
- Try requester approval through Swagger: HTTP 403.
- Restart server using same DB: case survives.
- Use manual Follow up; switch `FOLLOWUP_SECONDS=60` for scheduled behavior and restart.
- Break a model provider endpoint; local fallback appears in the audit. Never claim provider quality without measuring it.

Validated patch download: use Swagger `GET /api/cases/{id}/patch` or `curl -H "Authorization: Bearer demo-reviewer" http://127.0.0.1:8000/api/cases/CASE_ID/patch -o candidate.patch`. In a disposable clone, `git apply --check candidate.patch` verifies applicability. Do not apply to production.
