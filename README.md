![Rookery AI Workshop: It’s Just a Config Change. One reward moves. Which player gets stuck? A reed heron stands on the island map.](docs/rookery-social.png)

# Rookery AI Workshop

In Rookery, players visit five islands to hatch a bird. A designer moves the free incubator from quest three to quest four. A returning player finishes the event. A new player cannot: the game now gives them an incubator **after** the action that requires it.

This case study asks a practical question about AI-assisted work: **instead of asking Codex to review every change, can it build a check that someone else can run?** The [original prompt](build-prompt.md) asks for a program that compares two rule files and reports the first action a player can no longer take. Codex produced the [Python checker](quest.py). Running it again needs neither Codex nor an account.

## What changed for the players?

The checker and the [playable game](Rookery.html) agreed on all six outcomes:

| Event rules | New player: no incubator | Returning player: one incubator |
|---|---|---|
| Original rules | Finishes all five quests | Finishes all five quests |
| Move the incubator reward one quest later | Stops at quest 4: cannot hatch the egg | Finishes all five quests |
| Keep the original rewards, but cut starting energy from two to one | Stops at quest 2: cannot collect the egg | Stops at quest 2 for the same reason |

The energy edit matters because it tests a different rule. The same program found a different blocker without a code change or another AI request. That demonstrates reuse. It does **not** measure hours saved or establish that two starting inventories represent every player.

## What transfers to other workflows?

1. **Define the comparison before asking for code.** Name the two versions, the starting condition to keep fixed, and the first difference worth reporting. For a support policy, that might mean running the same example request under the old and new eligibility rules.
2. **Test the check itself.** Compare a version with itself: it should report no new block. Then try a known failure. In Rookery, changing just one starting item explains how two testers can report opposite results and both be right.
3. **Separate evidence from the decision.** The checker reports who cannot finish and why. A designer decides whether those players were meant to finish. Keep the examples and the command so the next reviewer can challenge or repeat the result.

## Reproduce the findings

From the repository root, run these commands with Python 3.10 or later. The checker uses only the standard library.

```sh
python3 quest.py cases/original.json cases/original.json
python3 quest.py cases/original.json cases/moved.json
python3 quest.py cases/original.json cases/tired.json
python3 -m unittest -v
```

Compare the output with the saved [reward](evidence/moved.txt) and [energy](evidence/tired.txt) runs. To see the difference in the game, download [Rookery.html](Rookery.html), open it locally, and select **Expedition setup → Reward moved**. Play once as **New** and once as **Returning**.

The [game source](game/), [rule files](cases/), [recordings](deck/media/), and [slide text](deck/slides.json) are available under the [MIT license](LICENSE). See the [build and contribution guide](docs/development.md) to change an example or regenerate the evidence.

## Review the presentation

1. Open [Present-Rookery.html on GitHub](Present-Rookery.html) and select **Download raw file**. If you cloned the repo, use the file in its root folder.
2. Open the downloaded file in Chrome or Chromium. The 18-slide presentation runs offline with its recordings and playable scenes embedded.
3. Use **←** and **→** to move between slides. Slides **8–9** show the two players at the same quest. Slide **12** shows what happens when energy changes instead. No live demo is required.

The [Q&A guide](QA.md) covers the rules, the limits of the experiment, and ways to apply the method elsewhere.
