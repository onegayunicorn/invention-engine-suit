# Fix Log — Cloud AI and Robustness (Studio Miniapp)

All fixes are in `apps/studio-miniapp/`.

| # | File | Change | Reason |
|---|---|---|---|
| F1 | `cloud-assistant.js` | Runtime detection now treats **any** missing Miniapps SDK (`listModels`/`callModel` absent) like the standalone case: controls disable and the honest "runtime required" status shows, instead of a silent failure or a generic error after a delay. | Cloud AI should fail loudly and honestly on plain static hosting / `file://`. |
| F2 | `cloud-assistant.js` | `extractText(result)` is guarded: falls back to `result.text`, `result.content`, `choices[0].message.content` or `choices[0].text`; empty output still raises `EMPTY_OUTPUT`. | SDK accessor absence must not throw a `TypeError` that masks the real response shape. |
| F3 | `main.js` | Image generation checks `callStructured` availability first; missing runtime shows the standalone-friendly notice and returns early before touching controls. | Avoids partial state changes when the platform runtime is absent. |
| F4 | `main.js` | `extractMediaAssets(result, {kind:'image'})` guarded with a fallback to `result.assets[]`; temporary-asset promotion requires `canPromote` **and** a callable `promoteFile`, otherwise the save-error notice shows cleanly. | Prevents `TypeError` on response shapes from different runtime versions. |
| F5 | `main.js` | `AbortSignal.timeout(12000)` in the GitHub token check is feature-detected; unsupported browsers omit the signal rather than throwing. | Compatibility with older Safari / embedded webviews. |
| F6 | `service-worker.js` | App-shell cache list includes `miniapp.i18n.json`. | The i18n fallback catalog was previously not precached, causing an offline fetch miss. |
| F7 | root (studio) | Removed duplicate `README (2).md`; canonical `README.md` retained. | Reduces confusion in the published bundle. |

## Integrity notes

- No fake model credentials or endpoints were added; cloud calls still require the host platform.
- Missing runtime states use existing i18n strings (`cloud.runtimeRequired`, `error.aiUnavailableStandalone`).
- Reference snapshots were not modified functionally; only non-runnable challenge artifacts were removed.
