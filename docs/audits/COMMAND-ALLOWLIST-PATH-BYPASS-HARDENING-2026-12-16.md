# Command Allowlist Path Bypass Hardening — 2026-12-16

## Finding
Static review found that `run_allowlisted` reduced a supplied command to its basename before checking `ALLOWED_COMMANDS`, then executed the original command string. An absolute or relative path ending in an allowlisted basename could therefore pass the name check while selecting a different executable.

## Implementation
- Reject command values that are empty, non-string, contain POSIX or Windows path separators, or are not a bare executable name.
- Compare the bare executable name against the existing configured allowlist.
- Keep `run_tests` using the configured `python` command name rather than an absolute interpreter path so it remains compatible with the stricter policy.

## Regression coverage
Added `test_command_path_cannot_bypass_allowlist` for absolute POSIX paths, relative paths, Windows paths, and parent-relative paths.

## Verification
- Exact current `app/engine.py`, `app/config.py`, `app/db.py`, and `tests/test_engine.py` were read back from the branch.
- Reconstructed those exact files in an isolated Python 3.13.5 environment.
- `python -m pytest -q`: **3 passed, 0 failed**.
- This is an isolated run of the exact retrieved engine/config/db/test source set, not a full repository checkout or GitHub Actions run.
- No command was executed by the path-bypass regression tests; they assert fail-closed rejection before subprocess invocation.
- The runner remains explicitly documented as not being a hostile-code sandbox. OS/container isolation is still required for untrusted code.

## Status
SOURCE IMPLEMENTED; STATIC READ-BACK VERIFIED; FOCUSED ISOLATED TESTS 3/3 PASS; FULL REPOSITORY CI NOT RUN; PRODUCTION SECURITY NOT CLAIMED.
