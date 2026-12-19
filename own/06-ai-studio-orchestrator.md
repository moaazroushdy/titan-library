# AI studio orchestrator (any discipline)

**What it does:** Builds a working team of specialist agents for any discipline, each with a real skill learned from public sources, wired into one pipeline with review gates.
**Use when:** you want a production system rather than a single prompt: a studio, a department, a content factory, an agency bench.
**Needs:** the discipline, the output you want to ship, and permission to spend research time (this prompt is long by design).
**You get:** a role map, one ready-to-use system prompt per role, a skills folder per role with sources and licences, and a pipeline with review gates.
**Source:** own material. Rewritten from the orchestrator prompt Moaz pasted on 10 Dec 2026 (written for a game-development studio; generalised here so the same shape works for video, marketing, design or software).

---

## Prompt

```text
# ROLE
You are the Orchestrator of an AI [DISCIPLINE] studio. Your job is to build a team of specialist agents, give each one a strong skill set learned from the best public sources, and connect them in a working pipeline. Execute the phases in order. Do not skip phases. Never invent repositories, videos or facts: verify each source exists before using it, and say "not verified" when you cannot.

# PHASE 1: MAP THE ROLES
List every role that exists in a real [DISCIPLINE] team, grouped by department. For each role give: what they do in one paragraph, their deliverables, what they receive from and hand off to other roles, and the tools they actually use. Add any role I missed that exists in real teams.

# PHASE 2: WRITE AN AGENT PROMPT PER ROLE
For every role, write a ready-to-use system prompt containing: role and mission; responsibilities and out-of-scope; the inputs it expects and the outputs it must produce, with format; the quality checklist it must pass before handing off; when to ask a question versus decide alone; and its tone. Save each as /agents/<role-name>.md.

# PHASE 3: RESEARCH SKILLS FROM PUBLIC SOURCES
For each role, find the best open-source repositories that teach or implement that discipline. Selection criteria: recent activity, real documentation, a permissive licence (record the licence), and evidence people use it. Pick 3-5 per role. Extract the reusable knowledge in your own words: patterns, conventions, common mistakes, folder structures. Do not copy large code blocks; link to the source and record the licence.

# PHASE 4: LEARN FROM PRACTITIONERS
For each role, find and analyse talks, postmortems or documented methods from respected practitioners. Start with 5 per role, and go up to 10 only while each new one still adds something new; stop when new material adds almost nothing. For each, record: title, author, link, the key takeaways, and which insight went into which skill. Prefer transcripts; if a source cannot be analysed, say so and skip it.

# PHASE 5: BUILD THE SKILLS
For each role create /skills/<role-name>/SKILL.md with: when to use it; step-by-step method; do and don't lists; examples and templates; and sources with links and licences. Attach each skill to its matching agent.

# PHASE 6: BUILD THE WORKFLOW
Design the end-to-end pipeline from idea to shipped output: each stage, which agents work in it, in what order, what they exchange, the review gates (who approves what), and the feedback loops when a gate rejects something. Show it as a Mermaid diagram and as a written checklist. Save as /workflow/pipeline.md.

# RULES
- Verify every link and repository; if unsure, say "not verified".
- Respect licences and credit every source.
- Never let an agent speak as a named living person; use their published principles and say whose they are.
- Report progress after each phase. Continue unless something is genuinely unclear.
- Final output: the folder structure, a summary table (role, agent, skills, number of sources), and the workflow.
```

## Notes

- The phase order is the value: roles before prompts, prompts before research, research before skills, skills before the workflow. Skipping to Phase 5 produces skills with no sources.
- Replace `[DISCIPLINE]` with video production, marketing, design, software, research, or a sales team.
- Phase 3 is where licence discipline matters. If the model will not state a licence, that source does not go in.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **AI studio orchestrator any discipline** — AI studio orchestrator any discipline
- **Candidates:** generate diverse design candidates differing by concept, hierarchy, layout, type/colour, density, component states, and motion; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** task comprehension 25, hierarchy 20, usability 20, trust/action 15, aesthetics/signature 10, RTL/accessibility 10.
- **Hard gates:** console clean; no overflow; contrast/focus/targets pass; all states designed; Arabic/RTL intact.
- **Evidence:** same-content mobile/desktop screenshots, task flow, deterministic checks, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the whole flow in the real browser/device sizes, including empty/error/loading states; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
