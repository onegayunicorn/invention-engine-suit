# INVENTION ENGINE
**Imagine Beyond. Design Precisely. Prove What Works.**

A local-first invention workbench based on the supplied Identity & Operating Constitution.

## Run
Requires Python 3.10+. No third-party dependencies.
- Windows: double-click `start.bat`
- macOS/Linux: run `./start.sh`
- Or: `python run.py`
Open http://127.0.0.1:8765

Project records are stored in `data/invention_engine.sqlite3`. Run tests with `python -m unittest discover -s tests -v`.

## Included capabilities
Project creation and editing; deterministic concept exploration; component registry; technical claim/evidence ledger; Visual Design DNA; revision snapshots; registry-derived SVG architecture view; slash-command console; Markdown and JSON export; JSON import; local SQLite persistence.

## Integrity boundary
The local concept generator is deterministic scaffolding, not an autonomous scientific authority. This app does not browse literature, generate photorealistic images, create CAD geometry, run physics simulation, or perform physical tests. It never claims those activities occurred. Claims default to UNKNOWN. Unknown dimensions remain unknown. Proposals are labelled HYPOTHETICAL. A text prompt, image, drawing specification, CAD model, simulation and tested prototype are distinct deliverables.

The server binds to localhost by default. Do not expose it to an untrusted network without authentication, TLS and a security review. No telemetry, cloud account or external API is used.
