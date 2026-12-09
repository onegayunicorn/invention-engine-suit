# Merge Notes

## Sources ingested

| Source | Destination | Notes |
|---|---|---|
| Generated document scaffold (`InventionEngine_Project/...` nested copy) | `InventionEngine_Project/` | Double nesting removed; sections 00–12, web app, modules, manifest, constitution kept intact. |
| `Invention-Engine-Studio-main` miniapp PWA | `apps/studio-miniapp/` | Cloud/offline assistants, gallery, publish controls; robustness fixes applied (see FIX_LOG.md). |
| `INVENTION_ENGINE_v1.0` Python workbench | `apps/workbench-api/` | Stdlib REST API + SQLite; tests and docs retained; runtime `data/` excluded from source. |
| Qwen standalone HTML | `apps/qwen-visualizer/index.html` | Wrapped with a README; no backend dependency. |
| Three reference snapshots (invention-engine, prompt-engine, video-engine) | `reference_sites/<name>/` | Offline captures; hub index added. |

## Structure decisions

1. **One navigation hub** (`dashboard/index.html`) links every runnable entry point and shows
   the reality-tag legend and command palette shared across the suite.
2. **Document scaffold remains the constitution backbone**; its `project_manifest.json` maps
   sections, modules, visual modes, tags and commands.
3. **Apps stay independent**: the PWA, Python API and visualizer do not share a build step; the
   hub provides navigation only, so each runs in its natural environment (browser / local server).
4. **Tests travel with the backend** (`apps/workbench-api/tests/`) and are also executed by the
   suite-wide runner (`test_pack/run_checks.py`).

## Removals

- `cdn-cgi/` Cloudflare challenge scripts from all three reference snapshots (non-functional capture noise).
- Duplicate `README (2).md` in the studio (canonical `README.md` retained).
- Runtime-generated `data/invention_engine.sqlite3` and `__pycache__/` from the workbench copy.
- Redundant nested parent folder around the scaffold copy.

## Additions

- `dashboard/` hub (HTML/CSS/JS/JSON).
- Root `index.html`, `README.md`, `project_manifest.json`, `package.json`, `.gitignore`.
- `reference_sites/index.html` hub for the three snapshots.
- `docs/MERGE_NOTES.md`, `docs/FIX_LOG.md`, backend docs mirrored under `docs/workbench/`.
- `test_pack/` runner, shell launcher and generated `TEST_REPORT.md`.

## Run matrix

| Component | Command | URL / result |
|---|---|---|
| Hub / static apps | open `dashboard/index.html` | Browser |
| Studio PWA | open `apps/studio-miniapp/index.html` | Browser; cloud AI requires Miniapps runtime |
| Qwen visualizer | open `apps/qwen-visualizer/index.html` | Browser |
| Workbench API | `cd apps/workbench-api && python3 run.py` | http://127.0.0.1:8765 |
| Suite static server | `python3 -m http.server 8080` at root | http://localhost:8080/dashboard/ |
