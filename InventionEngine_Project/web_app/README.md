# web_app — Invention Engine Dashboard

A lightweight, dependency-free web app that navigates the project sections, renders the
master manifest, displays the reality-tag legend, and exposes the operating command palette.

## Structure

```
web_app/
├─ index.html              # Dashboard entry
├─ pages/                  # One HTML page per project section
├─ assets/
│  ├─ css/                 # main.css, dashboard.css, truth_protocol.css
│  ├─ js/                  # app.js, router.js, manifest_loader.js, reality_tags.js, commands.js
│  └─ data/                # sections.json, reality_tags.json, commands.json
└─ README.md
```

## Run

- Direct: open `index.html` in a browser (fallback embedded data works offline).
- Server: from the project root run `python3 -m http.server 8080`, open `/web_app/`.

## Expected file types

`.html`, `.js`, `.css`, `.json`
