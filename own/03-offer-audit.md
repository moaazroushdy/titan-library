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
