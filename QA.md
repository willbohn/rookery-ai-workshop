# Q&A pocket guide

## If you only remember one answer
Codex helped write the checker. Local code compares two versions under explicit rules. A person decides whether the difference matters.

| If someone asks… | A short answer you can read aloud |
|---|---|
| What is a config? | Data the game reads: the order of quests, what each costs and what it gives. Moving a reward changes behavior without changing the game code. |
| Do I need to code or buy Codex? | No login or model is needed to run the finished checker. For a first automation, bring someone who knows the rule two examples with expected outcomes. Coding help is useful for building the first tool. |
| Why not ask ChatGPT to read the spreadsheet? | You can. But the next editor must ask again and check another answer. Here they can run the same rules and get the exact step and missing item every time. |
| Why not just write Python yourself? | Absolutely. Codex supplied the first implementation from the stated contract. The durable value is the reusable check; we didn’t benchmark Codex against a programmer. |
| Did it find a real game bug? | It reproduces a deliberately authored progression bug in our own playable game, not a bug in a commercial title. All game screenshots come from playing the offline client. Six UI runs matched the checker. |
| How is this different from a unit test? | Unit tests verify invariants such as “you cannot spend a reward before earning it.” The comparison evaluates previously unseen input values against two versions. A discovered case can then become a regression test. |
| Does it search for the absolutely smallest failure? | No optimization or general minimizer. We deliberately vary one integer between 0 and 1; this gives a minimal pair for this example. We do not infer a percentage of real players. |
| What if both versions are broken? | Both sides still print their absolute completion counts and blockers. “No newly blocked action” does not mean “healthy.” Use an absolute completion requirement as well if design demands it. |
| What if quest IDs change or paths branch? | This version rejects mismatched ordered IDs. For branches, align by stable actions, track reachable states and bound the search. Distinguish “one route exists” from “every supported route works.” |
| What about randomness or a daily reset? | Inject a controllable clock and seeded randomness; replay paired seeds, include boundary times, and report distributions. The current deterministic example measures neither. |
| Why trust the simulator if Codex wrote it? | Don’t trust it by authorship. Verify deliberate counterexamples, compare to identical data, and replay selected outcomes in the authoritative client. Where possible, invoke real game rules rather than maintain a second implementation. |
| What would CI block? | Today valid comparisons exit zero even when reporting a regression; it’s a review report. A production gate needs structured output and a separately owned policy for which changes block release. Do not gate on prose or assume every difference is a bug. |
| What is the runtime? | One pass over the ordered quest sequence per profile/version; work depends on resources mentioned in each row, including sorting cost keys. The two-profile example says nothing about production-scale runtime. |
| How would I choose profiles? | Begin with explicit boundaries: completely new, minimum qualifying, and one unit below. Add profiles from known issues or approved aggregate data. No personal player histories are needed here. |
| What does UX actually get? | A reproducible state worth observing: an empty account sees an impossible task. That identifies a field-test question, not a conclusion about how users feel. |
| Can this save my team time? | Maybe. Compare hands-on time, corrections and missed cases on comparable work, including initial setup. Stop if people spend longer inspecting the checker than doing the task. |
| What information went to the model? | An original fictional specification. The public source includes the build prompt. Operational logs and account identifiers are not needed to reproduce the checker. Follow your own company’s approved data rules. |

## Timing if you want it (not required to understand any slide)
0–5: slides 1–4, request and two accounts. 5–11: slides 5–7, contract and control. 11–18: slides 8–11, diagnosis and decision. 18–23: slides 12–14, second edit and limits. 23–27: slides 15–18, transfer and takeaway. 27–30: Q&A; if quiet, use “why not just write Python?” and “what if both versions are broken?”
