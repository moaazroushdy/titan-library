# Idea to one-page business plan

**What it does:** Turns a wish ("I wish there was...") into a one-page business plan: name, one-liner, buyer, pain, value, channels, revenue, costs, partners, validation steps, first-year cost, and the risks.
**Use when:** an idea is still a sentence and you want to see whether it survives contact with a table.
**Needs:** one sentence of the wish, the city or market, and how much money and time you can lose.
**You get:** a single table you can show someone, plus the three assumptions that would kill the idea if wrong.
**Source:** borrowed. Adapted from the "Startup Idea Generator" prompt in [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) (prompt text dedicated to the public domain under CC0-1.0; the repo dual-licenses its code under MIT). The table columns are the original's; the assumptions, the local-market step and the kill criteria were added.

---

## Prompt

```text
Turn my wish into a one-page business plan I can test. Do not flatter the idea; if it is weak, say where.

MY WISH: [for example: "I wish there was a place near me that fixes phones in an hour"]
MY MARKET: [city, country, who lives there]
MY LIMITS: [money I can lose, hours per week, skills I have]

Produce one markdown table with these rows, each answered in one or two lines:
- Idea name and one-liner
- Target buyer (one person, described)
- The pain, in their words
- Main value proposition
- What they use today instead, and why it fails them
- Sales and marketing channels, in the order I should try them
- Revenue streams, with a realistic first price in local currency
- Cost structure: the three biggest costs, with monthly estimates
- Key activities I must do weekly
- Key resources and partners I do not have yet
- Validation: the cheapest test that would prove demand in 7 days, and the number that means "stop"
- Estimated first-year cost to operate
- The three risks most likely to kill it

Then, outside the table:
1. THE THREE ASSUMPTIONS that decide whether this works, each with the cheapest way to check it this week.
2. WHAT WOULD MAKE ME NOT DO THIS.
3. THE FIRST SALE: who exactly I ask first, and the words I use.

Rules: prices in my local currency, and say where each number comes from (a real quote, a competitor's page, or an estimate you label). No market-size fantasy. If I cannot serve this buyer profitably at the price I named, say so with the arithmetic.
```

## Notes

- The kill criteria matter more than the plan: an idea you cannot falsify cheaply will cost you a year.
- Ask for local currency and local channels explicitly; a generic plan written for the US market is worthless in Cairo.
