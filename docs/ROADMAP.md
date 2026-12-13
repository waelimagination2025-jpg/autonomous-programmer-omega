# Roadmap and acceptance gates

1. **MVP foundation (included):** project/task registry, planning adapter, command allowlist, test runner, audit events, API/dashboard.
2. **Repository intelligence:** git status/diff, tree indexing, language detection, dependency inventory.
3. **Patch-based coding:** generate patch artifacts in isolated worktrees; never overwrite user files silently.
4. **QA loop:** test selection, failure classification, bounded repair attempts, regression evidence.
5. **GitHub integration:** branch/PR creation behind explicit approval and verified connector credentials.
6. **Sandboxing:** Docker/Windows Sandbox adapter with resource and network controls.
7. **Release engineering:** signed manifests, reproducible packaging, provenance and rollback.

Definition of done for production requires threat modeling, sandbox validation, integration tests, and successful runs against representative real repositories. This package is not yet that production release.
