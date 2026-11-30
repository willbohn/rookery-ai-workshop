# Build and contribute

Run commands from the repository root. No model, credentials, or server is needed to use the checked-in game or presentation.

## Rebuild the example

- **Game:** `python3 game/build.py` bundles the original art, game code, and rule files into `Rookery.html`.
- **Checker:** `python3 -m unittest -v` tests the Python rules. The original [build prompt](../build-prompt.md) was supplied to Codex CLI 0.171.0 in a read-only session. The response became `quest.py`; asking a model to generate it again is optional and may produce different code.
- **Game captures:** With Python Playwright and Chromium installed, run `python game/capture.py` to replay all six cases and save the screenshots. Run `python game/verify_journey.py` to check completion, blocked states, cancellation, and restart through the controls.
- **Gameplay recordings:** `python deck/film.py` records the game with Playwright, Chromium, and FFmpeg. On Linux, `env -u WAYLAND_DISPLAY KITTY_DISABLE_WAYLAND=1 bash deck/film-terminal.sh` records the checker with kitty, Xvfb, and FFmpeg. The terminal clips show inspections and runs of the saved code, not the original Codex session.
- **HTML presentation:** With Pillow installed, `python deck/build_html.py` bundles the slide text, recordings, images, and game. `python deck/verify_html.py` uses Playwright and Chromium to check the resulting file in isolation with networking disabled.
- **Static backups:** `python deck/build.py` requires `python-pptx`. Export its PowerPoint output with `libreoffice --headless --convert-to pdf --outdir . Rookery-Game-Workflow.pptx`. These formats do not include playable scenes.

The [diagnostic report](../report.py) is separate from the game. `python3 report.py cases/moved.json > report.html` renders a report locally; `sh capture.sh` generates report images and text. Screenshots under `evidence/game/` come from the playable client.

## Contributions

Keep examples fictional and reproducible. AI-assisted contributions are welcome. Explain what was generated and how it was checked. Run the relevant tests and refresh affected captures. Report suspected security issues privately to the repository owner; do not attach secrets or player records.
