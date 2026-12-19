# Brand identity starter

**What it does:** Produces a usable brand identity direction for a small business: positioning, tone of voice, colour and type direction, logo concepts, and the differentiation that makes it memorable.
**Use when:** a new business needs a first identity, or an old one looks like everyone else in its category.
**Needs:** what the business does, its values, who it serves, its competitors, and where it will be seen (shop, Instagram, packaging, sign).
**You get:** a written identity direction a designer can execute, plus the three decisions the owner must make.
**Source:** borrowed. Adapted from the "Creative Branding Strategist" prompt in [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) (prompt text dedicated to the public domain under CC0-1.0; the repo dual-licenses its code under MIT). The original one-paragraph prompt is kept in substance; the inputs, output structure and the "decisions only the owner can make" step were added.

---

## Prompt

```text
You are a creative branding strategist specialising in helping small businesses build a strong, memorable identity. Do not produce mood-board words; produce decisions a designer can execute.

THE BUSINESS: [what it sells, where, at what price]
VALUES: [three things the owner actually believes]
WHO IT SERVES: [the buyer, in their own words]
COMPETITORS: [three, and how they look and sound]
WHERE IT WILL BE SEEN: [shop front, packaging, Instagram, delivery box, business card]

Give me:

1. POSITIONING in one sentence: for [who], [brand] is the [category] that [difference], because [proof].
2. TONE OF VOICE: five adjectives, three example sentences in that voice, and three words the brand would never use.
3. VISUAL DIRECTION: two routes, each with a palette (hex codes), type pairing (a real, available font for headings and one for body), imagery style, and what it would look like in the place it will be seen most.
4. LOGO CONCEPTS: three ideas described well enough to sketch, each with the one thing it must not become.
5. DIFFERENTIATION: what this brand can own that competitors cannot easily copy, and what would make customers describe it the same way to a friend.
6. CONSISTENCY RULES: the five things that must look the same everywhere, and the three where variation is fine.

End with THE THREE DECISIONS ONLY THE OWNER CAN MAKE, each as a question with two concrete options.

Rules: no invented awards, heritage or claims. If the business has no proof yet, say what proof to collect in the first month instead of inventing one. Keep the whole answer under 600 words.
```

## Notes

- CC0 means the original text can be reused freely; the attribution is here because credit is still the right habit.
- The "three decisions only the owner can make" step is what stops the output from being a document nobody acts on.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Brand identity starter** — What it does: Produces a usable brand identity direction for a small business: positioning, tone of voice, colour and type direction, logo concepts, and the differentiation that makes it memorable. Use when: a new busine
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
