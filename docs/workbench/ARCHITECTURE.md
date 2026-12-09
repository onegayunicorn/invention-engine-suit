# Architecture
- `static/`: browser-native UI and ES module client.
- `invention_engine/server.py`: Python standard-library HTTP and JSON API.
- `invention_engine/database.py`: SQLite persistence and revision snapshots.
- `invention_engine/engine.py`: deterministic concept scaffolding and Markdown export.
- `invention_engine/visuals.py`: registry-derived SVG diagram.
- `docs/`: constitution, visual protocol, commands and prototype guide.

API: `GET /api/projects`, `POST /api/projects`, `GET/PUT /api/projects/{id}`, `GET /api/projects/{id}/diagram`, `POST /api/projects/{id}/explore`, `/components`, `/claims`, `/select-concept`, `/snapshot`, `/export`, `POST /api/import`, `GET /api/classifications`.

The app is local-first and has no authentication because it binds to localhost by default. Do not expose it to an untrusted network without authentication, TLS, rate limiting and threat review. User-entered text is escaped in the browser and XML-escaped in SVG.

External model providers, web research, CAD kernels, image generation and simulation are not claimed as completed integrations. Add them only as explicit adapters with provenance, capability checks and failure handling.
