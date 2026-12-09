# Test Pack

`run_checks.py` performs:

1. Required file/folder presence.
2. JSON validity across the suite (excluding vendor captures).
3. JavaScript syntax checks via `node --check` for app modules, plus inline scripts of the
   single-file visualizer.
4. Local `src`/`href` reference resolution for every HTML page (external URLs skipped).
5. Python unit tests for `apps/workbench-api` (`unittest discover`).
6. Live REST API smoke test on an ephemeral port (classifications list, project create, list).
7. File-type inventory.

Results are written to `test_pack/TEST_REPORT.md`; the runner exits non-zero on hard failures.

Run: `python3 test_pack/run_checks.py` (or `sh test_pack/run_tests.sh`).
