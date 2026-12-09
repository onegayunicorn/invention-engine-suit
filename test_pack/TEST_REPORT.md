# Test Report — Invention Engine Suite

**Result:** 7/7 checks passed

| # | Check | Status | Detail |
|---|---|---|---|
| 1 | required files and folders | PASS | 16 paths present |
| 2 | JSON validity | PASS | 23 files parsed |
| 3 | JavaScript syntax (node --check) | PASS | 20 script(s) OK |
| 4 | HTML local references | PASS | 185 references resolve |
| 5 | Python unit tests (workbench-api) | PASS | test_claim_defaults_unknown (test_database.StoreTests.test_claim_defaults_unknown) ... ok
test_component (test_database.StoreTests.test_component) ... ok
test_snapshot (test_database.StoreTests.test_snapshot) ... ok
test_empty (test_engine.Tests.test_empty) ... ok
test_explore (test_engine.Tests.tes |
| 6 | REST API smoke test | PASS | classifications=7; created=INV-20ED68E884; listed=1 |
| 7 | File inventory | PASS | (no-ext)=4, .bat=1, .bib=1, .cad=1, .css=19, .csv=1, .html=23, .js=35, .json=23, .md=80, .pdf=2, .png=9, .py=9, .sh=2, .svg=5, .toml=2, .webmanifest=3 |

## Notes
- External URLs and CDN references are intentionally skipped; they are not local files.
- The workbench API uses ephemeral port 8799 during the smoke test and its database directory is removed afterward.
- Run again with: `python3 test_pack/run_checks.py`
