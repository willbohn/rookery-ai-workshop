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

## Run the CI checks

[GitHub Actions](../.github/workflows/ci.yml) runs on pull requests, pushes to `main`, manual dispatch, and Mondays at 05:23 UTC. [Dependabot](../.github/dependabot.yml) checks for Python and GitHub Actions updates weekly. Run `python3 -m unittest -v` for the fast check. CI uses Python 3.10 and 3.15 to test the rules, compare the CLI output with all three saved runs, and check the README transcript.

To check local Markdown links, images, heading anchors and `CITATION.cff`, install `cmark-gfm` and run these commands in a Python 3.14 virtual environment on Linux x86-64. The validator verifies the schema checksum and skips external links.

```sh
python -m pip install --only-binary=:all: --require-hashes -r .github/requirements-docs.txt
schema=$(mktemp)
curl -fsSL https://raw.githubusercontent.com/citation-file-format/citation-file-format/1.2.0/schema.json -o "$schema"
python docs/verify_docs.py "$schema"
rm "$schema"
```

For the full workshop check, start in a clean checkout. The build commands overwrite both HTML downloads. CI uses Linux x86-64, Python 3.14, Node.js, ShellCheck, and Google Chrome. Locally, Chromium with H.264 support also works.

```sh
python3.14 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: --require-hashes -r .github/requirements-ci.txt
ruff check --select E9,F --target-version py310 .
node --check game/art.js
node --check game/play.js
shellcheck capture.sh deck/film-terminal.sh
python game/build.py
python deck/build_html.py
git diff --exit-code --stat HEAD -- Rookery.html Present-Rookery.html
python game/verify_journey.py
python deck/verify_html.py
python verify_accessibility.py
```

If a download differs, review the source change and commit the rebuilt file with it. The browser tests open each download in isolation with networking disabled. They exercise all six journeys, recovery from blocked quests, all 18 slides, seven videos, and four playable scenes. Review visual changes and static backups manually. Run `actionlint` after editing workflows.

The game check compares each trip with the Python checker. The slide check also requires each expected image to load and decode. To capture a failed browser check locally, set `ROOKERY_DIAGNOSTICS` to an empty directory outside the checkout. CI keeps failure screenshots and Playwright traces for three days. Use only fictional inputs. Traces can include page content and actions.

The keyboard smoke test checks focus and control names, game overflow at 320 and 390 pixels, and slide text clipping at 960 × 640. It does not replace screen reader testing or a visual review.

## Contributions

Keep examples fictional and reproducible. AI-assisted contributions are welcome. Explain what was generated and how it was checked. Run the relevant tests and refresh affected captures. Report suspected security issues privately to the repository owner; do not attach secrets or player records.
