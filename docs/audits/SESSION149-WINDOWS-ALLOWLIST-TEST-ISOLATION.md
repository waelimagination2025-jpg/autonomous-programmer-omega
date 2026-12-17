# Session149 — Autonomous Programmer Windows Allowlist Test Isolation

Date: 2026-12-16
Branch: `test/engine-allowlist-isolated-event-20261216`
Base: PR #2 branch `fix/windows-python-allowlist-normalization-20261216`.

## Finding

The current `test_run_tests_accepts_windows_python_executable` exercises `run_tests()`. That function calls `run_allowlisted()`, which persists a command event through `app.engine.event`. In the repository, the SQLite schema is initialized by `app.main.startup()`; root `conftest.py` only configures import path and does not initialize DB tables. A clean isolated test module therefore fails with `sqlite3.OperationalError: no such table: events`.

## Change

For this unit test only, replace `app.engine.event` with a no-op using pytest's `monkeypatch`. This isolates the Windows argument/allowlist behavior from the unrelated persistent audit-store dependency. Production application code is unchanged.

## Verification

- Source blobs read from PR #2: `app/engine.py` `aafba0673995619544a0c52906c74b568030a1dc`; `app/config.py` `7064bb29540cb9417424b7cb359a9f920f473418`; `app/db.py` `96d91a5c1c591b24158c8f0189098fb1a5f8c4a1`.
- PR #2 test source before patch: `7fef870bad0e1b09be6ab822c03a70a7b56dd074`.
- Session149 test branch blob after patch: `76ff9f14da82eca8e4f35948c89caa8fd4b3de69`.
- Before test isolation, a clean source-equivalent run produced 3 passed / 1 failed solely because `events` had not been initialized.
- After isolation, source modules and test module compiled successfully and pytest returned **4/4 PASS**, process return code 0.
- pytest version was 9.0.2; repository requirements specify pytest >=8,<9. No dependency was installed or changed.
- subprocess execution was mocked in the Windows-path test; no external/untrusted code ran.

## Security boundary

This fix only makes the unit test deterministic. It does not upgrade the allowlist/workspace model into a hostile-code sandbox. OS-level process/container isolation, network restrictions, file-system policy, resource ceilings and secret isolation remain open requirements.
