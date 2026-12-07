# Project guide
Focus Tasks is a dependency-free browser demo. Keep task logic in tasks.js and DOM logic in app.js. Use textContent for user input. Run `node --test tasks.test.cjs` after changes. Do not commit credentials or personal data. GitHub Pages deployment is optional and not configured.

## Frontier Tech Lab
Keep independent experiments under `labs/`. Preserve the original Focus Tasks demo. Run `python maintenance/maintain.py` for the configured smoke checks; optional-dependency labs require separate verification. Report skipped and failed checks accurately. Prefer small reviewed changes, and do not commit generated reports or build artifacts.
