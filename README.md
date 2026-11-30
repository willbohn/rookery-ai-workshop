# It’s Just a Config Change: Automating Game Workflow Checks with Codex

**Rookery AI Workshop** is a 30-minute talk about using AI to build a repeatable check for a decision your team makes often. The example is a small game, but the method also applies to support policies, design reviews, and schedule changes. Presenters and players need only a browser. The source, fictional inputs, original art, recordings, and tests are included under the [MIT license](LICENSE).

**Program description:** Moving a quest reward by one row can strand new players while every tester with an established account sails through. Follow a real Codex-assisted build of a local checker, see two different event edits replayed, and learn how to automate a recurring decision without asking AI to make it for you.

**Present this file: [Present-Rookery.html](Present-Rookery.html).** Download and open in Chrome or Chromium. Use ←/→ and Full screen. All 18 slides, recorded gameplay, terminal recordings, and playable scenes are inside that one file. The recordings tell the whole story without playing live. PDF and PowerPoint are superseded static backups. [Q&A and pacing](QA.md) · [Standalone game](Rookery.html).

Build the canonical HTML with `python deck/build_html.py` (Pillow); it uses the checked-in media. To recapture: `python deck/film.py` (Playwright, Chromium, FFmpeg) and `env -u WAYLAND_DISPLAY KITTY_DISABLE_WAYLAND=1 bash deck/film-terminal.sh` (kitty, Xvfb, FFmpeg on Linux). `python deck/verify_html.py` copies the deck alone into an empty folder, disables networking and checks the actual media, navigation and game scenes. The terminal footage is a new capture of inspecting/running the saved checker, not a recording of the original Codex generation.

## Play the game or present the screenshots

Download `Rookery.html` and open it locally. Tap the gold island marker, then take the action. Use **Expedition setup** to restart with different rules and a different inventory. To reproduce the split on slide 9, choose **Reward moved**, play as **New**, then repeat as **Returning**. No installation, network, account or location permission needed.

The current deck uses actual screenshots from these playthroughs; enlarged panels are crops, not mockups. All island scenery, equipment and bird artwork are original SVG drawn in `game/art.js`. Rebuild the standalone game with `python3 game/build.py`. To test and recapture it, install Python Playwright and Chromium, then run `python game/capture.py` from the root. This plays all six profiles/rules combinations offline and checks them against Python. Build the current PowerPoint with `python deck/build.py` (requires python-pptx), then `libreoffice --headless --convert-to pdf --outdir . Rookery-Game-Workflow.pptx`.

A blocked expedition explains the missing item. Choose **Restart with original rules**, then **Start from shore** to play a finishable trip. **Keep playing** cancels without losing progress. The final screen shows the field badge. Run `python game/verify_journey.py` with Playwright and Chromium to test all six player/rule combinations, restart, and cancellation through the UI.

## Replay the evidence

From the repository root with Python 3.10+:

```sh
python3 quest.py cases/original.json cases/original.json
python3 quest.py cases/original.json cases/moved.json
python3 quest.py cases/original.json cases/tired.json
python3 -m unittest -v
```

The baseline completes five quests for both starting inventories. Moving the incubator leaves the empty account stuck on quest four; the returning account still finishes. Cutting starting energy instead blocks both accounts at quest two. The checker reports differences without deciding whether they should block release. Malformed inputs and incompatible quest sequences are errors.

## Build and presentation source

- `build-prompt.md` is the prompt actually supplied to Codex CLI 0.171.0 in a read-only ephemeral session. It returned `quest.py` as source; local Python ran the comparisons. Regeneration with a model is optional and may produce different code.
- `cases/` is an original fictional event, not an export from a game. `report.py` uses the same simulator; `evidence/` contains its actual command output and screenshots of the local HTML report, not screenshots from a commercial game. Generate a card without Chromium: `python3 report.py cases/moved.json > report.html` and open it locally.
- `sh capture.sh` regenerates the earlier diagnostic report cards and text. Those cards are not game screenshots. `deck/slides.json` holds the current presentation copy.
- The demo uses no player data, game assets, logos, external media or production credentials. No model or remote service is needed to replay or present. Names of products identify the tools used, not an endorsement. The local visuals and fixtures were made for this talk. See [LICENSE](LICENSE).

## Contributions
Keep examples fictitious, respectful and reproducible. AI-assisted contributions are welcome; explain what was generated and how it was checked. Run the unit tests and refresh affected captures before proposing a change. Report suspected security issues privately to the repository owner; do not attach secrets or player records.
