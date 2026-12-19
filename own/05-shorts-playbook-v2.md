# Shorts playbook, v2 (six modules)

**What it does:** Audits or builds a Short against six connected modules: the distribution gates, the first 1.5 seconds, retention structure, engineered engagement, thumbnails and titles, and upload momentum.
**Use when:** your Shorts get made but not distributed, or one broke out and you want to repeat it deliberately.
**Needs:** the Short or its script, the first frame, the title, the hashtags, and your last ten results.
**You get:** a module-by-module pass/fail, the two fixes worth doing before the next upload, and a clear split between what is measured and what is only claimed.
**Source:** own material. Rewritten from the six-module Shorts playbook Moaz pasted on 11 Dec 2026 (a marketing text, author unnamed). The structure is kept; its unsourced numbers are quarantined below and are not targets.

---

## Prompt

```text
You are auditing a Short against six modules. Be concrete. Separate what is measured from what is only claimed: if a number is not from my analytics or a source I name, label it "claim, unverified" and never turn it into a target.

THE SHORT: [link, or the script plus a description of the first frame]
THE TITLE AND HASHTAGS: [as published or planned]
MY LAST TEN SHORTS: [views, average view duration, retention after 2s, comments, shares]

Module 1 — DISTRIBUTION. Describe the three phases as a hypothesis, not a fact: small test audience, then wider clusters if retention holds, then broad push. What in my Short earns the second phase? What in my data shows it did or did not?

Module 2 — THE FIRST 1.5 SECONDS. Nobody reads the title in a swipe feed. Check my first frame: does it interrupt the pattern of the feed (a different visual world, mid-motion, an object that does not belong)? Does it start at the inciting incident or the result instead of a preamble? Is the on-screen text inside the safe zone and readable at a glance?

Module 3 — RETENTION STRUCTURE. Check the script for "but / therefore" causality: does every line open a question the next line answers? Where are the dead spots? Is there a visual reset every 1.5-3 seconds (cut, punch-in, overlay, sound)? Are the last two seconds protected with a payoff, a clean cut or a loop that makes sense?

Module 4 — ENGAGEMENT. Is the comment invited by the premise (a ranking, a dilemma, a take people will argue with) rather than by begging? Is there a pinned comment written before publishing that adds context or a question? What would make this shareable as social currency (a counter-intuitive fact, a shortcut, a "send this to the friend who...")?

Module 5 — PACKAGING. Frame 1 is the feed thumbnail: does it work on its own? If I make a custom 9:16 cover, does it win the channel grid and search, keeping faces and words inside the centre crop? Is the title 35-50 characters, blending a curiosity gap with words people actually search?

Module 6 — UPLOAD MOMENTUM. Scheduled 1-2 hours before my audience's peak? If a previous Short broke out, are there 3-5 structural spin-offs planned while that audience cluster is warm? Is there a Related-video link to a longer piece? And the rule that never changes: never delete and re-upload a flop inside 48-72 hours.

Output:
1. PASS / FAIL per module, one line each, with the evidence you used.
2. THE TWO FIXES worth doing before the next upload, ranked by effect per minute of work.
3. WHAT I SHOULD NOT TOUCH.
4. THE UNVERIFIED CLAIMS in this playbook that I must not treat as targets: say so explicitly.

Keep it under 500 words.
```

## Quarantined claims (do not turn these into targets)

The pasted playbook contains numbers with no source. They are kept here so nobody mistakes them for measurements:

- "more than 30% swipe away in the first two seconds and distribution stalls"
- "elite channels aim for 75%+ stayed-to-watch"
- "Shorts earn roughly 31% of the comments per view that long-form earns", attributed to "data across 1.4+ million channels"
- "22-45 second sweet spot"
- "35-50 character titles" (a useful house style, not a measured law)

The only numbers that should drive a decision here are the channel's own analytics: retention after the first two seconds, average view duration, and the outlier list.

## Notes

- Module 5 has one dated, checkable fact worth verifying before relying on it: custom Shorts thumbnails were rolled out to creators during 2026. Check YouTube's own help page before planning around it.
- Modules 2, 3 and 6 are the ones that survive contact with real analytics.
- The playbook's own closing instruction to "use this in both skills" was Moaz's instruction to his agent, not part of the method.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Shorts playbook, v2 six modules** — What it does: Audits or builds a Short against six connected modules: the distribution gates, the first 1.5 seconds, retention structure, engineered engagement, thumbnails and titles, and upload momentum. Use when: your
- **Candidates:** generate diverse production/QC candidates differing by workflow, check order, evidence capture, threshold, and repair lever; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** defect detection 35, false-alarm control 20, speed/cost 15, evidence quality 15, learning value 15.
- **Hard gates:** hard gates cannot be averaged away; no fake scores; calibrated probability only; final artifact verified in real environment.
- **Evidence:** frame/evidence strip, gate ledger, before/after metrics, calibration log; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the shipped/published whole and feed measured outcomes into the next climb; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
