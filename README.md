![Rookery AI Workshop: It’s Just a Config Change. One reward moves. Which player gets stuck? A reed heron stands on the island map.](docs/rookery-social.png)

<h1 align="center">Rookery AI Workshop</h1>

<p align="center">
  <strong>Use AI to build a check you can run without AI.</strong><br>
  Explore five islands in an offline game, then use Python to find the first quest a player can no longer finish.
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge"></a>
  <a href="https://github.com/willbohn/rookery-ai-workshop/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/willbohn/rookery-ai-workshop/ci.yml?branch=main&amp;label=CI&amp;style=for-the-badge"></a>
  <a href="quest.py"><img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white"></a>
  <a href="#play-the-game"><img alt="Play offline" src="https://img.shields.io/badge/Play-offline-12645E?style=for-the-badge"></a>
  <a href="#workshop-slides"><img alt="Workshop: 18 slides" src="https://img.shields.io/badge/Workshop-18%20slides-F4B860?style=for-the-badge"></a>
</p>

<p align="center">
  <a href="#play-the-game">Play the game</a> ·
  <a href="#run-the-checker">Run the checker</a> ·
  <a href="#results">Results</a> ·
  <a href="#workshop-slides">Workshop slides</a> ·
  <a href="QA.md">Q&amp;A</a> ·
  <a href="#contributing">Contributing</a>
</p>

---

## One quest, two players

A designer moves the free incubator from quest 3 to quest 4. Players need it to hatch the egg, but now they earn it **after** the egg hatches. Only the returning player brought a spare.

| New player · no incubator | Returning player · one incubator |
|:---:|:---:|
| ![Quest 4 blocks the new player. The pack holds an egg but no incubator.](evidence/game/moved-0.png) | ![At the same quest, the returning player can select Light the incubator.](evidence/game/moved-ready.png) |

## Play the game

1. On GitHub, open [Rookery.html](Rookery.html) and select **Download raw file**. If you cloned the repo, use the file in its root folder. Open it in your browser.
2. In **Expedition setup**, choose **Reward moved** and **New account**. Select **Start from shore**.
3. Play until you reach **Hatch the egg**. Select **Visit Lantern House**. The button now reads **Blocked · missing incubator**.
4. Open **Expedition setup** again. Keep **Reward moved**, switch to **Returning**, and select **Start from shore**. This time, when you visit Lantern House, you can select **Light the incubator**.

---

## Run the checker

Codex wrote the [Python checker](quest.py) from the [original prompt](build-prompt.md). The checker compares two rule files twice, first with no incubator and then with one. Each player starts with the same inventory in both versions. You need only Python 3.10 or later, with no packages to install or account to set up.

From the repository root, compare the original rules with the moved reward:

```sh
python3 quest.py cases/original.json cases/moved.json
```

The new player stops at quest 4. The returning player finishes all five quests:

```text
Starting incubators: 0
  Before: completed 5/5
  After:  completed 3/5; blocked at Hatch the egg [q4] (incubator: required 1, available 0)
  First newly blocked: Hatch the egg [q4] (incubator: required 1, available 0)
Starting incubators: 1
  Before: completed 5/5
  After:  completed 5/5
  First newly blocked: none
```

## Results

The checker matched the [saved game screenshots](evidence/game/) in all six cases. Each row links to the saved checker output.

| Event rules | New player | Returning player |
|---|---|---|
| [Original event](evidence/original.txt) | Finishes all five quests | Finishes all five quests |
| [Reward moved](evidence/moved.txt) | Quest 4: no incubator to hatch the egg | Finishes all five quests |
| [Low energy](evidence/tired.txt) | Quest 2: no energy to collect the egg | Quest 2: no energy to collect the egg |

For **Low energy**, the rewards stay in place, but starting energy drops from two to one. The same checker caught a different problem without a code change or another AI request.

> [!NOTE]
> These two starting inventories show why testers can disagree. They don't tell us how many players would get stuck or whether the checker saves time.

To reproduce the other rows, compare the original rules with themselves, then try the energy change:

```sh
python3 quest.py cases/original.json cases/original.json
python3 quest.py cases/original.json cases/tired.json
```

Then run the tests:

```sh
python3 -m unittest -v
```

---

## What transfers to other workflows?

1. **Define the comparison before asking for code.** Name the two versions and the starting condition to keep fixed. Specify which difference to report. For example, check whether the same support request qualifies under the old and new rules.
2. **Test the check itself.** Compare a version with itself. It should report no new block. Then try a known failure and verify it in the actual product.
3. **Separate evidence from the decision.** The checker reports who cannot finish and why. A designer decides whether those players were meant to finish. Keep the examples and the command so the next reviewer can repeat the result.

## Workshop slides

1. Open [Present-Rookery.html on GitHub](Present-Rookery.html) and select **Download raw file**. If you cloned the repo, use the file in its root folder.
2. Open the file in Chrome or Chromium. The 18-slide presentation runs offline with its recordings and playable scenes embedded.
3. Use **←** and **→** to move between slides. Slides **8–9** show the two players at the same quest. Slide **12** shows what happens when energy changes instead. No live demo is required.

The [Q&A guide](QA.md) covers the rules, the limits of the experiment, and ways to apply the method elsewhere.

---

## Contributing

See the [build and contribution guide](docs/development.md) to change the [game](game/) or [rules](cases/), refresh the [recordings](deck/media/), or edit the [slide text](deck/slides.json).

## License

[MIT](LICENSE) © Rookery workshop contributors

Author: [Will Bohn](https://github.com/willbohn) · [ORCID 0009-0006-8731-496X](https://orcid.org/0009-0006-8731-496X) · [Cite this workshop](CITATION.cff)
