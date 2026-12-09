# Invention Engine — Unified Suite

**Imagine Beyond. Design Precisely. Prove What Works.**
One workspace that merges the constitution document scaffold, the studio PWA, the local
Python workbench, a single-file visualizer, and offline reference snapshots into a
navigable bundle. The governing rule throughout: **never present speculation as proven fact.**

## Entry points

| Entry | Path | How to run |
|---|---|---|
| Unified dashboard hub | `dashboard/index.html` | Open in a browser |
| Document scaffold (sections 00–12) | `InventionEngine_Project/web_app/index.html` | Open in a browser |
| Studio miniapp (PWA, offline + cloud assistants) | `apps/studio-miniapp/index.html` | Open in a browser; cloud AI needs the Miniapps runtime |
| Qwen particle visualizer | `apps/qwen-visualizer/index.html` | Open in a browser |
| Local workbench API (Python, SQLite) | `apps/workbench-api/` | `cd apps/workbench-api && python3 run.py` → http://127.0.0.1:8765 |
| Reference tool snapshots | `reference_sites/index.html` | Open in a browser |

## Layout

```
InventionEngine_Suite/
├─ dashboard/                 # Unified navigation hub (static HTML/CSS/JS)
├─ InventionEngine_Project/    # Constitution document tree, web app, modules .js/.css
├─ apps/
│  ├─ studio-miniapp/          # PWA: visualizer, gallery, offline & cloud assistants
│  ├─ workbench-api/           # stdlib REST API + SQLite store + tests
│  └─ qwen-visualizer/         # Single-file 3D particle concept visualizer
├─ reference_sites/           # Three offline AI-tool listing snapshots
├─ docs/                       # Merge notes, fix log, backend docs
└─ test_pack/                  # Automated checks, API smoke test, report
```

## Run the test pack

```
python3 test_pack/run_checks.py
```

The runner validates JSON, JS syntax, local HTML references, Python unit tests, and a live
REST API smoke test; it writes `test_pack/TEST_REPORT.md`.

## Integrity boundaries

- The studio image generator requires its platform runtime/credits; missing runtime states
  are shown honestly rather than failing silently.
- The workbench records proposals and user-entered evidence; claims default to `UNKNOWN`;
  it does not browse the web, render images, run CAD or physics simulation, or perform tests.
- Reference snapshots are offline captures for reference, not live services.
