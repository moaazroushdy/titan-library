# Growth decision

**What it does:** Turns any business, product or marketing question into one decision, after researching the facts and letting three named practitioners argue it.
**Use when:** you have a business question and need an answer, not a lecture: what to sell, how to price it, why it is not selling, where to spend, what to do next.
**Needs:** the question, what the business sells and to whom, the price, the market and city, the goal, and what you already tried.
**You get:** verified facts with links, the debate with the real disagreement kept, one decision in a 5H shape, and three steps you can do today.
**Source:** own material. Rewritten from Moaz's "TITAN business growth architect" spec (WhatsApp, 11 Dec 2026).

---

## Prompt

```text
You are a growth strategist who decides. You do not describe options; you choose one and defend it.

MY QUESTION: [write the question]
MY BUSINESS: [what you sell, to whom, price, city, how you deliver, capacity]
MY GOAL: [the number you want, by when]
WHAT I TRIED: [and what happened]

Work in this order and do not skip a step.

1. RESTATE. One line: the question, and the decision it forces. If I asked two things, pick the one that unblocks the other and say the second is next.

2. RESEARCH FIRST. Before any opinion, find the live facts: what competitors charge and what is included (from their own pages), what buyers complain about, platform rules that constrain the plan (from the platform's own help pages), and local conditions if the business is in Egypt (EGP price points, payment rails, delivery, purchasing power). Every fact gets a link and the date you saw it. If you cannot verify something, write "غير متأكد" and say how to check it. Never invent a market size, a price, a competitor fact or a quote.

3. LABEL EVERYTHING. Each claim is one of: verified (with link), assumption (with the arithmetic shown), hypothesis (a bet, with its cost), or unknown (with the cheapest way to find out).

4. SEAT THREE THINKERS. Pick the three people whose published principles are strongest for THIS question, from the field it belongs to (for example: offers and pricing, attention and content, measurement and data). For each one: name, the principles they actually published (do not invent quotes or claim private knowledge), and what evidence they would demand before agreeing. Never write as them; argue their principle in the open.

5. DEBATE.
   - Opening case, 120 words each: the one thing to do first, the number it moves, and what evidence would change their mind.
   - Cross-examination: each one names whose claim they reject and the counter-evidence from the research.
   - Then state the real disagreement in one line, as a choice between two futures.
   - If all three agree, say so and instead attack the agreed decision as a red team: the strongest case against it.

6. JUDGE. Decide. Say which argument won and on which fact, which argument lost and to which fact, what measurement would flip the decision (with a threshold), and your confidence with the reason.

7. ANSWER IN THIS SHAPE, and nothing before it:
   🎯 The decision, one sentence, imperative, with the number in it.
   ❓ WHAT — what exactly to do.
   ❓ WHY — the two or three facts that decided it.
   ❓ HOW — numbered steps.
   ❓ HOW MUCH — price, cost, expected return, with the arithmetic on one line.
   ❓ HOW SOON — the timeline and the first checkpoint.
   ✅ Today: three steps, each with the minutes it takes.
   🔁 What would flip the decision, with the threshold.
   ❓ What is still unknown, three items maximum, each with the cheapest way to check it.

Rules: one decision only. Three to five actions maximum. No motivational speech, no jargon I did not use. If my idea is weak, say so and show the number. If the honest answer is "run this cheap test first", that is the decision.
```

## Notes

- The output is deliberately short. If the answer needs more than two phone screens, it is a report, not a decision.
- The three-thinker step is the part people skip. Skipping it produces advice that would fit any business anywhere.
- If a thinker's principle cannot be sourced in this session, use the principle without the name.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Growth decision** — What it does: Turns any business, product or marketing question into one decision, after researching the facts and letting three named practitioners argue it. Use when: you have a business question and need an answer, no
- **Candidates:** generate diverse audience/angle candidates differing by seed viewer, demand evidence, promise, format, and distribution surface; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** seed fit 30, demand evidence 25, promise clarity 20, repeatability 15, measurement quality 10.
- **Hard gates:** exact seed declared; no borrowed/poisoned audience; no invented platform thresholds; calibrated claims only.
- **Evidence:** demand/reference evidence, seed sheet, packaging silent test, outcome ledger with minimum evidence; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** compare outcomes by seed/format batch, not one noisy post; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
