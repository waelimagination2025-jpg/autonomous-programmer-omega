# Architecture

- FastAPI control plane (`app/main.py`).
- SQLite persistence (`app/db.py`).
- Workspace confinement and allowlisted subprocess runner (`app/engine.py`).
- Model adapter for OpenAI-compatible local endpoints (`app/model.py`).
- Static dashboard (`app/static/index.html`).

The MVP deliberately separates task planning from code execution. A future coding agent should produce reviewable patches in a disposable workspace, run tests, and request human approval before any repository write or release.
