# TITAN library

The shelf: every prompt, playbook and method worth keeping, cleaned up so that **one prompt gives one result**.

Two repos, two jobs:

| Repo | What it is | Open it when |
| --- | --- | --- |
| **titan-growth** (the engine, a separate repo) | Takes one business question and returns one decision: research with links, three named practitioners arguing, a fixed 5H answer, and a plan for today. It carries a worked example, so it stays private for now. | You have a question and need an answer rather than a prompt. |
| **titan-library** (this repo) | The shelf. Prompts you paste into any model, each one doing one job, with what it needs and what it gives. | You know what you want to produce and need the words to produce it. |

If you are not sure which one to open: need a decision, use the engine; need to make something, use the shelf.

## Use one prompt in three steps

1. Open a file in `own/` or `borrowed/`. Read the four header lines: **what it does**, **use when**, **needs**, **you get**.
2. Copy the block under **Prompt**. Fill every `[bracket]` with your own facts. Do not delete the brackets you cannot fill: write "unknown" and let the prompt handle it honestly.
3. Paste it into any model (GPT, Claude, Gemini). If the output ignores a step, paste again with that step quoted back at it.

Every prompt is written to refuse the same three things: invented numbers, fake urgency, and advice that would fit any business anywhere.

## The shelf

<!-- INDEX:START -->

### His own material

| Prompt | What it does | Use when | Source |
| --- | --- | --- | --- |
| [Growth decision](own/01-growth-decision.md) | Turns any business, product or marketing question into one decision, after researching the facts and letting three named practitioners argue it. | you have a business question and need an answer, not a lecture: what to sell, how to price it, why it is not selling, where to spend, what to do next. | own |
| [Grand Slam offer builder](own/02-grand-slam-offer.md) | Builds or rebuilds an offer that is hard to say no to, using the value equation, obstacle reversal, three tiers, honest guarantees and a real objection map. | you are launching something, your offer is not converting, or you are about to cut your price to compete. | own |
| [Offer audit](own/03-offer-audit.md) | Scores an existing offer on six dimensions, then tells you whether the problem is the offer or the traffic, and the three changes that move it. | something is already selling but badly, or nothing is selling and you cannot tell why. | own |
| [Shorts method, v1 (the working creator's loop)](own/04-shorts-method-v1.md) | Runs one Short from topic to post-publish read, using the loop a working creator shared: pick a topic that is a command about a viewer habit, script it card by card, pass a pre-publish check, then read retention instead of views. | you are producing Shorts regularly and want a repeatable loop rather than one-off ideas. | own |
| [Shorts playbook, v2 (six modules)](own/05-shorts-playbook-v2.md) | Audits or builds a Short against six connected modules: the distribution gates, the first 1.5 seconds, retention structure, engineered engagement, thumbnails and titles, and upload momentum. | your Shorts get made but not distributed, or one broke out and you want to repeat it deliberately. | own |
| [AI studio orchestrator (any discipline)](own/06-ai-studio-orchestrator.md) | Builds a working team of specialist agents for any discipline, each with a real skill learned from public sources, wired into one pipeline with review gates. | you want a production system rather than a single prompt: a studio, a department, a content factory, an agency bench. | own |

### Borrowed from open source

| Prompt | What it does | Use when | Source |
| --- | --- | --- | --- |
| [Brand identity starter](borrowed/01-brand-identity-starter.md) | Produces a usable brand identity direction for a small business: positioning, tone of voice, colour and type direction, logo concepts, and the differentiation that makes it memorable. | a new business needs a first identity, or an old one looks like everyone else in its category. | CC0-1.0 · [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) |
| [Idea to one-page business plan](borrowed/02-idea-to-one-pager.md) | Turns a wish ("I wish there was...") into a one-page business plan: name, one-liner, buyer, pain, value, channels, revenue, costs, partners, validation steps, first-year cost, and the risks. | an idea is still a sentence and you want to see whether it survives contact with a table. | CC0-1.0 · [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) |
| [Price finder](borrowed/03-price-finder.md) | Finds the price buyers will actually pay, from three inputs: what buyers say, what competitors charge, and what the business needs to earn. Then gives a price, a ladder, and an opening offer to test. | you are about to guess a price, or a price is not converting and you cannot tell whether it is too high or too low. | MIT · [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) |

<!-- INDEX:END -->

## Own material vs borrowed material

- **`own/`** is Moaz's material: specs, playbooks and methods he wrote or collected and handed over. Rewritten as prompts, not pasted walls of text. Each file says which original it came from and when.
- **`borrowed/`** is open-source material from other people, adapted to the same shape. Every borrowed file names the repo, the licence, and exactly what was changed. Nothing is copied verbatim from a repo whose licence does not allow it.

The two folders are kept apart on purpose, so nobody ever confuses his method with someone else's. `CREDITS.md` has the full table.

## Adding a prompt

1. Pick a folder. If it is his, `own/`; if it came from elsewhere, `borrowed/`.
2. Name it `NN-job-name.md`, with the header block: **What it does**, **Use when**, **Needs**, **You get**, **Source**.
3. Put the prompt itself in a fenced `text` block, with `[brackets]` for every input.
4. Add a short **Notes** section: the limits, and what to verify before trusting the output.
5. Regenerate the table:

```bash
python3 scripts/build_index.py --write
```

## The rules this shelf follows

- One prompt, one job. A prompt that does two things does neither well.
- Every input is a bracket the user fills. No prompt assumes facts about the user's business.
- No prompt invents a market size, a price, a competitor fact or a quote. Where a number is needed, the prompt asks for it or labels it.
- No prompt impersonates a living person. Published principles, attributed, argued in the open.
- If a source's numbers are unsourced, they are quarantined in the file's notes and marked as claims, never turned into targets.

## Licence

MIT for everything in this repo. See `LICENSE`. Borrowed material keeps its own licence, listed in `CREDITS.md`.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** business
- **Stage map:** source/idea → essence → framework → application example → final library coherence
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: objection/offer/proof list fills toward the decision.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

## Abdo Builds Things skills in this pipeline (owner order 2026-12-19)

Extracted by studying the Abdo Builds Things channel; canonical source: https://github.com/moaazroushdy/abdo-builds-things-skills (money figures there are the creator's claims pre-expenses, never profit promises). Invoke each skill at its pipeline stage, not as parked files:

- `skills/abdo-builds-things/agent-ops-claude-md/SKILL.md` — session start / repo operating rules: standing laws, subagents by difficulty.
- `skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md` — pre-delivery gate: contact sheet, reference comparison, invented-items file before owner sees output.
- `skills/abdo-builds-things/model-benchmark-known-answer/SKILL.md` — model/tool selection before generation spend: known-answer tests + credit measurement.
- `skills/abdo-builds-things/guides-lead-magnet/SKILL.md` — publish/distribution stage: every video/experiment becomes a tools page + calculator that captures leads.

Hard gates stay: approved start/proof frame before render, agent QC before delivery, break-even math before production spend, no invented numbers.

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: pain/identity/objection-first opening toward the decision. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
