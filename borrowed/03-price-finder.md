# Price finder

**What it does:** Finds the price buyers will actually pay, from three inputs: what buyers say, what competitors charge, and what the business needs to earn. Then gives a price, a ladder, and an opening offer to test.
**Use when:** you are about to guess a price, or a price is not converting and you cannot tell whether it is too high or too low.
**Needs:** four price answers from real buyers (or a survey you can run in a day), three competitors' actual prices, and your cost per unit.
**You get:** an acceptable price range with its four points, the price to charge, a good/better/best ladder, and an opening offer with an end date.
**Source:** borrowed. Method and question set adapted from the `founder-pricing` skill in [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) (licence MIT). The Van Westendorp range, the competitor check and the margin check are theirs; the wording, the local-currency step and the "no invented range" rule were adapted here.

---

## Prompt

```text
You are pricing a product. Price is the fastest lever on margin and the one most often guessed. Do not guess.

THE PRODUCT: [what it is, what it does for the buyer]
MY COST PER UNIT: [variable cost, including delivery and fees]
MY FIXED COSTS: [per month]
CAPACITY: [how many I can deliver per month]
BUYER ANSWERS, if I have them: [for each buyer, four answers: at what price is it so cheap you doubt the quality / a bargain / getting expensive but still worth it / too expensive to consider]
COMPETITORS: [three, with their price and what is included]

1. THE RANGE. If I gave you buyer answers, compute the four points: the price below which too many think it is too cheap to be good, the price with least resistance, the price where as many call it a bargain as call it expensive, and the price above which too many will not buy. If I have no buyer answers, say so and do not invent a range: give me the four survey questions instead, and tell me the minimum number of buyers to ask.

2. WHAT COMPETITORS CHARGE. Compare like with like: what does their price include? Name the nearest substitute, including the do-nothing option.

3. WHAT THE BUSINESS NEEDS. At each candidate price, compute margin per unit, contribution after delivery cost, and the number of units to break even on my fixed costs. Show the arithmetic in one line per price.

4. DECIDE. Give me: the price, and why it sits there (range, competitors, margin); a good / better / best ladder with a real reason to step up each rung; and an opening offer (intro price or bonus) that does not train buyers to wait for discounts, with its end date.

5. WHAT WOULD CHANGE THE PRICE. The two facts that would move it, and how to get them cheaply.

Rules: every number either comes from my inputs or is labelled an estimate with the reasoning. No "value-based pricing" hand-waving without a number attached. If my cost structure cannot support the price the market accepts, say that plainly.
```

## Notes

- Real buyer answers beat simulated ones every time. The prompt refuses to invent a range for exactly that reason.
- In Egypt, check the price against what the category actually sells at in EGP, and remember that a price a buyer cannot pay online may not be a price at all: check the payment rail before the price.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Price finder** — What it does: Finds the price buyers will actually pay, from three inputs: what buyers say, what competitors charge, and what the business needs to earn. Then gives a price, a ladder, and an opening offer to test. Use wh
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
