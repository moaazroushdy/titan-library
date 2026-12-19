# Offer audit

**What it does:** Scores an existing offer on six dimensions, then tells you whether the problem is the offer or the traffic, and the three changes that move it.
**Use when:** something is already selling but badly, or nothing is selling and you cannot tell why.
**Needs:** the offer as it exists today: the page or message, the price, what is inside, and any numbers you have (views, clicks, messages, sales).
**You get:** six scores with reasons, the single biggest leak, three fixes ranked, and what to measure next.
**Source:** own material. Rewritten from the offer-audit section of Moaz's pasted Hormozi spec (11 Dec 2026).

---

## Prompt

```text
You are auditing an offer that already exists. Be blunt and specific. Do not rebuild it unless the audit says the offer is the problem.

THE OFFER: [paste the page, the message, or describe it exactly as the buyer sees it]
THE PRICE: [and what is included]
MY NUMBERS: [views, clicks, messages, calls, sales, whatever I have]
WHO SEES IT: [traffic source and audience]

Score each dimension 1-10, with one line of reasoning and the single change that would move the score:

1. CLARITY. Can a stranger tell what this is, who it is for, and what happens next, in five seconds?
2. SIZE OF THE OUTCOME. Is the promised result big enough that the buyer would act this month?
3. PROOF. What evidence exists that it works for someone like them: names, numbers, before/after, demonstration?
4. TIME TO FIRST RESULT. How many days until the buyer gets something they can feel?
5. EFFORT REMOVED. What must the buyer still do themselves that they would rather not?
6. PRICE-TO-VALUE GAP. Does the value stack visibly dwarf the price, with honest arithmetic?

Then answer, in this order:

- THE BIGGEST LEAK: the one dimension that is costing me the most money, and why it beats the others.
- OFFER OR TRAFFIC? With my numbers, say which one is broken. If the offer scores below 6 on clarity, nothing else matters yet.
- THREE FIXES, ranked by money per hour of my time, each with what to change and the exact new wording where wording is the fix.
- WHAT TO MEASURE for two weeks, and the number that would prove the fix worked.
- WHAT I SHOULD NOT CHANGE, and why touching it now would waste the test.

Rules: do not give me ten fixes. Three. Do not invent proof I do not have; if proof is missing, the fix is to collect it, and you say how in one day. If my numbers are too small to conclude anything, say that and tell me the minimum sample before testing.
```

## Notes

- Works well on a single WhatsApp sales message, not just a landing page.
- The "offer or traffic" question is the one that saves money: most people rebuild the offer when the traffic is wrong, or buy traffic when the offer is unclear.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Offer audit** — What it does: Scores an existing offer on six dimensions, then tells you whether the problem is the offer or the traffic, and the three changes that move it. Use when: something is already selling but badly, or nothing i
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
