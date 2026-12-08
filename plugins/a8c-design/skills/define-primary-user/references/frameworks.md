# Frameworks reference — define-primary-user skill

Loaded section-by-section by the `define-primary-user` SKILL.md workflow. Self-contained sections; do not require reading the whole file.

## JTBD (Jobs To Be Done) — for Step 1

Use these prompts to generate segments. Read these BEFORE proposing candidates.

### The core question

*"When someone installs this product, what hire are they making?"*

The user is not hiring "a tool." They are hiring an outcome — *"make my pricing stop being a guess,"* *"stop being the bottleneck on product writeups,"* *"give me confidence that the books are right."* Each distinct hire is a candidate segment.

### Probes to generate hires

- What did this person give up to make room for the product? (Time? An agency relationship? A spreadsheet? Their own attention?)
- What were they doing yesterday that the product changes?
- What progress are they trying to make that they keep failing at?
- What anxiety, if any, does the product remove?

### Behavioral specificity check

Each segment must answer: *"What did this person do, by name, in the last 30 days that signals they are this segment?"*

- "Tech-savvy small business owners" — too abstract; can't be verified.
- "Operators who, in the last 30 days, signed up for at least one paid AI tool AND installed at least one new plugin themselves" — verifiable in a screener.

## Constraint funnel — for Step 2

### Two-tier structure

| Tier | Definition | Illustrative example | What it does to a segment |
|---|---|---|---|
| Hard constraint | Product cannot function without it | "Has admin access to a WordPress site" / "Runs a Stripe-connected store" / "Manages a real product team" — whatever the product literally requires | Failure = dropped from funnel |
| Friction / soft | Acquirable with motivation in under an hour | "Has or will install one new plugin" / "Has or will acquire an API key (~10 min, ~$0–20/mo)" / "Has or will create a developer account" | Failure = stays in funnel, annotated with onboarding cost |

When the user describes a constraint, force a classification: *"Hard or friction? If a motivated user could acquire this in under an hour, it's friction."*

### What "annotated with onboarding cost" looks like

A segment that hits friction stays in the funnel BUT carries a note like:
> "Lands if onboarding includes a 10-min API-key acquisition walkthrough."

That note becomes a product/content requirement in the Step 2 "Onboarding cost for the bullseye" section. Friction is not just filtered out — it surfaces work the team needs to do.

### Ranking rubric (after the funnel)

For each segment surviving the hard-constraint filter, score 1-5 on:

- **Fit** — does the product, as it exists today, do the job they're hiring for? Not roadmap. Today.
- **Reachability** — can we find 5 of them for moderated research in 2 weeks? Cheap = high, slow/uncertain = low.
- **Value (to them)** — is the pain meaningful enough that they'd install software for it? Daily pain > monthly pain.
- **Value (to us)** — strategic fit. Lifetime value, expansion, learnings.

Multiply (or sum — multiplication exaggerates differences, useful when you want one to clearly win). Top score = bullseye candidate.

### The forcing question

If the user can't pick one bullseye: *"If you could only run a research study on ONE of these segments next month, which one? The other becomes 'not serving in v1.'"*

If the user can't name anyone they're not serving: *"Then everyone is your customer? What forces you to make a choice? Budget? Time? Engineering capacity?"*

## Screener question rubric — for Step 3

### Three failure modes to reject

1. **Demographic.** *"Are you 35-55?"* / *"Do you run an SMB?"* — fact, not behavior. Behavior predicts; facts don't.
2. **Aspirational.** *"Do you value efficiency?"* — everyone says yes.
3. **Leading.** *"Do you ever feel overwhelmed by your store's operations?"* — telegraphs the right answer.

### What passes

- *"Walk me through the last time you {behavior}."* — concrete, verifiable, hard to fake.
- *"What {tool category} do you currently pay for, if any?"* — specific, behavioral.
- *"Who else, if anyone, works on {thing} with you?"* — relational, behavioral.

### The 5-minute check

Could a screener call verify the answer in 5 minutes? If not, the question is too soft. Aim for the moderator to know the answer from the participant's first 30 seconds of response.

### Channel-quality rubric

When evaluating recruitment channels, ask:

- **Pre-filter quality** — does the channel itself filter for the segment? (A Woo Slack community pre-filters for technical engagement.)
- **Volume** — can you reach 5 candidates in 2 weeks without exhausting it?
- **Selection bias** — what kind of person is over-represented? (Twitter = AI enthusiasts; Reddit smallbusiness = generalists not specifics.)

Always name 1-2 NOT channels with reasons. The negative list is as important as the positive one.
