# AUTONOMOUS PROGRAMMER Ω

A local-first, evidence-driven software engineering assistant. This initial release is an operational MVP foundation: project registry, task intake, safe workspace operations, allowlisted command execution, test runner, audit events, and an OpenAI-compatible local-model adapter.

## Status

- **Implemented:** FastAPI service, SQLite persistence, project/task APIs, workspace path confinement, command allowlist, pytest runner, model adapter interface, static dashboard, CI workflow, tests.
- **Not claimed:** fully autonomous production engineering, secure hostile-code sandboxing, unattended deployment, or guaranteed code correctness. Run untrusted code only in a separate OS/container sandbox.

## Quick start (Python 3.11+)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env   # Windows; on Linux use cp
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. API docs: http://127.0.0.1:8000/docs.

## Configure local GLM / OpenAI-compatible endpoint

Set `MODEL_BASE_URL`, `MODEL_NAME`, and optionally `MODEL_API_KEY` in `.env`. The adapter uses the chat-completions-compatible endpoint. Keep API keys out of Git. Without a configured endpoint, deterministic local planning responses are used; this is a safe fallback, not an LLM.

## Safety boundary

The command runner accepts only configured executable names and runs inside the selected project workspace. This is **not** a security sandbox: allowlisted programs can still access host resources. Use Docker/Windows Sandbox/another OS isolation layer before executing untrusted repositories. No automatic push, merge, deployment, deletion, or external publication is enabled.

## Main API

- `GET /api/health`
- `GET/POST /api/projects`
- `GET/POST /api/tasks`
- `POST /api/tasks/{task_id}/plan`
- `POST /api/projects/{project_id}/run-tests`
- `POST /api/projects/{project_id}/run-command` (allowlisted commands only)
- `GET /api/events`

Project roots must be under `WORKSPACE_ROOT` (default `./workspaces`).

## Verification

```bash
pytest -q
```

## GitHub

The included `.github/workflows/ci.yml` runs tests on pushes and pull requests. Configure repository secrets only if a later integration requires them. Review every patch before committing or publishing.
