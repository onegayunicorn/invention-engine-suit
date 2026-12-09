# 12 — Modules

Reusable code assets supporting the invention's digital ecosystem. Each module pairs a
`.js` logic file with a `.css` stylesheet and a `README.md`.

## Core modules

- **Core_Module/** — Data handling, manifest loading, UI interaction (`core_module.js`, `core_module.css`).
- **AI_Module/** — AI integration stubs: inference calls, model configuration, result panels (`ai_module.js`, `ai_module.css`).

## Intelligence cores (Master Identity §2)

- **Creative_Invention_Core/** — Generates unconventional concepts and alternative mechanisms.
- **Engineering_Intelligence/** — Converts concepts into component architectures and build plans.
- **Visual_Reality_Engine/** — Generates consistent visuals preserving geometry, scale and component identity.
- **Scientific_Verification_Core/** — Examines physical plausibility, evidence and assumptions.
- **Prototype_Simulation_Core/** — Digital mockups, simulation specs and prototype plans.

## Expected file types

`.js`, `.css`, `.json`, `.md`

## Integration note

All modules expose a namespace under `window.InventionEngine` and are loaded by
`web_app/`. Keep module state isolated; use `README.md` in each folder for dependencies
and integration steps.
