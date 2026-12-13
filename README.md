# AUTONOMOUS PROGRAMMER Ω

A local-first, evidence-driven software engineering assistant. This initial release is an operational MVP foundation: project registry, task intake, safe workspace operations, allowlisted command execution, test runner, audit events, and an OpenAI-compatible local-model adapter.

## Status
- **Implemented:** FastAPI service, SQLite persistence, project/task APIs, workspace path confinement, command allowlist, pytest runner, model adapter interface, static dashboard, CI workflow, tests.
- **Not claimed:** fully autonomous production engineering, secure hostile-code sandboxing, unattended deployment, or guaranteed code correctness.

## Quick start
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000 and API docs at /docs.

## Local model
Configure MODEL_BASE_URL, MODEL_NAME and optionally MODEL_API_KEY in .env for a compatible local model endpoint.

## Safety
The command runner uses an allowlist and argument arrays. It is not a security sandbox. Use OS/container isolation for untrusted code. No automatic push, merge, deployment or deletion is enabled.

## Verification
```bash
pytest -q
```
