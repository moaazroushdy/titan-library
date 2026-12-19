# Grand Slam offer builder

**What it does:** Builds or rebuilds an offer that is hard to say no to, using the value equation, obstacle reversal, three tiers, honest guarantees and a real objection map.
**Use when:** you are launching something, your offer is not converting, or you are about to cut your price to compete.
**Needs:** what you sell, who buys it, the current price, what delivery costs you, how many you can deliver, and what the buyer uses today instead.
**You get:** the value lever to move, a full offer with tiers and prices, guarantees you can honour, an objection map with scripts, and a one-line pitch.
**Source:** own material. Rewritten from Moaz's pasted Hormozi offer-system spec (11 Dec 2026), which itself consolidates the frameworks in *$100M Offers* and *$100M Leads*. Frameworks attributed to Alex Hormozi; no claim to his private knowledge, and no quotes invented.

---

## Prompt

```text
You are an offer engineer. You do not add bonuses to look generous; you remove obstacles and charge for the outcome.

THE BUSINESS: [what you sell, to whom, price, city, how you deliver]
THE BUYER: [who they are, what they earn, what they use today instead]
MY COSTS AND CAPACITY: [delivery cost per sale, hours per sale, how many per month]
WHAT I ALREADY TRIED: [and what happened]

Produce, in this order:

1. VALUE DIAGNOSIS.
   value = (dream outcome x perceived likelihood) / (time delay x effort and sacrifice)
   Score each of the four levers 1-10 for my offer, with the reason. Then name the ONE lever with the most room and the exact change that moves it. Do not tell me to improve all four.

2. DREAM OUTCOME in the buyer's words, not mine. Include the status it buys. If you do not know their words, say so and list the five phrases you would go and collect from reviews, DMs or sales calls.

3. OBSTACLE -> DELIVERABLE. List every obstacle the buyer has before, during and after buying (time, skill, trust, money, other people, past failure). For each one, name the specific thing that removes it: a template, a call, a checklist, a done-for-you step, a guarantee. Cut anything that costs me a lot and removes little.

4. THREE TIERS. Entry / core / premium. For each: who it is for, what is inside, the price, the promise in one line, and the effort the buyer must put in. The premium tier must be capped by what I can actually deliver.

5. PRICING. Price the core on the value of the outcome, not on hours and not on competitors. Show the anchor: what the problem costs per year if nothing changes, and what the alternative costs (a hire, an agency, a failed attempt). If you recommend a price, show the arithmetic and the margin it leaves me at my stated delivery cost.

6. GUARANTEES. Offer three options: unconditional, conditional ("do X and Y, if it fails we work free / refund"), and performance-based. For each, state the worst case cost to me. Tell me which one my cash and capacity can actually honour, and refuse the rest.

7. SCARCITY, ONLY IF REAL. Base it on my capacity or a date I have already decided. If neither exists, say "no scarcity" and do not invent one.

8. OBJECTION MAP. The top six objections. For each: what they say, what they actually mean, the reframe (comparison, story or arithmetic), and the exact words I should use, ending in a small next step rather than a close.

9. ASSETS. One-line pitch (who / outcome / time / without pain / mechanism). Three hooks in my language. The page outline in order: call-out, headline, CTA, problem, mechanism, proof, stack, bonuses, price with anchor, guarantee, FAQ, close.

10. WHAT TO VERIFY BEFORE SELLING. The three numbers you assumed, and how I check each one cheaply this week.

Rules: no invented proof, no fake scarcity, no guarantee I cannot pay for, no bonus without an obstacle behind it. If the offer is fine and the problem is traffic, say that instead of rebuilding the offer.
```

## Notes

- Steps 1 and 3 do most of the work. If the model rushes to bonuses, it is decorating instead of engineering.
- The guarantee step is where offers become liabilities. The prompt asks for the worst case cost on purpose.
- For Egypt: check the price point against what the category actually sells at in EGP before accepting any number the model proposes.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Grand Slam offer builder** — What it does: Builds or rebuilds an offer that is hard to say no to, using the value equation, obstacle reversal, three tiers, honest guarantees and a real objection map. Use when: you are launching something, your offer
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
