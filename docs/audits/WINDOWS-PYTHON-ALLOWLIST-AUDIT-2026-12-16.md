# Windows Python Executable Allowlist Audit — Session149
Date: 2026-12-16
Repository: waelimagination2025-jpg/autonomous-programmer-omega
Branch: fix/windows-python-allowlist-normalization-20261216

## Finding
The test runner delegates to run_allowlisted(root, sys.executable, ...). On Windows, sys.executable is normally named python.exe. The allowlist default contains python, while the prior basename comparison retained the .exe suffix. Consequently, run_tests() could reject the current Python interpreter on Windows before pytest starts, despite the README providing Windows setup instructions.

## Change
- Added a platform-neutral basename helper that normalizes both slash styles and strips a trailing .exe.
- Reused that helper in the command allowlist check.
- Added tests for Windows and POSIX executable names and for run_tests() using a Windows-style python.exe path.

## Verification
- Isolated source-equivalent pytest harness: 4/4 tests passed.
- Harness reconstructed the relevant engine/config/db modules and test file from GitHub-read source. It is not a full repository checkout or CI run.
- Runtime used pytest 9.0.2; repository requirements specify pytest >=8,<9, so the environment version is outside the declared range. No dependency was installed or upgraded.
- No untrusted code was executed; subprocess invocation in the Windows-path test was mocked.
- No merge, release or deployment.
