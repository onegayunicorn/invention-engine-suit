# 00 — Project Management

Administrative control layer: the master manifest, version history and stakeholder notes.

## Contents

- `project_manifest.json` — Master manifest with project ID, title, creation date, and a mapping of every top-level section to its folder path.
- `Notes.md` — Administrative notes, version history, and stakeholder contacts.
- `README.md` — This file.

## Expected file types

`.json`, `.md`

## Rule

The manifest is the single source of truth for section paths and revision status.
Never rename a folder without updating `project_manifest.json`.
