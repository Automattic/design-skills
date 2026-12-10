---
name: define-primary-user
description: Use when the user needs to define, clarify, or stress-test a product's primary user / target user / ICP / primary segment. Triggers - "who is our user", "primary user", "target user", "ICP", "segmentation", "are we serving the right group", "who should we recruit for research". Produces a segmentation map, then an ICP statement, then a recruitable filter, grounded in product constraints and (optionally) repo/external evidence.
---

# Define primary user

Drive a structured Q&A in three steps. Each step has a clear input, a method, and a written output before moving on. The skill is opinionated — push back when answers feel aspirational, refuse to output more than one bullseye, and reject non-behavioral screener questions.

## Before starting

1. If files are available, check whether `docs/research/INPUTS.md` exists in the current project. If yes, read it as the evidence pack. Otherwise accept an uploaded evidence file or work from the conversation. When file access is available but the inputs file is missing, ask the user:
   > "I don't see `docs/research/INPUTS.md`. Want to (a) create one now together, (b) point me at an equivalent file, or (c) run conversational-only with no repo grounding?"

   If creating it, record the product or feature and desired outcome, the stated primary user, known hard constraints and friction surfaces, and relevant evidence with source references. Mark missing information as open questions.

   *(The skill uses `docs/research/` as the conventional home for the inputs file and the dated output. Create the directory if the user picks option (a). If the user's repo uses a different research-docs convention, ask where to write instead.)*
2. Confirm the topic of this run (e.g., "primary user", "pricing-tier ICP"). The topic becomes part of the output filename.
3. Announce: "Running define-primary-user for {topic}. I'll walk through three steps: segmentation map → ICP → recruitable filter."

## Step 1 — Segmentation map

**Method.** Apply a JTBD lens: *"When someone installs this product, what hire are they making?"* List 3-5 distinct hires.

For each hire, name the actual person/role making that hire (the segment). Express each segment in **behavioral** terms — not demographic. Behavioral means: what they do Monday morning, what tools they already pay for, where they ask questions when stuck, the last time they did something similar.

Anti-pattern check: if a segment description could apply to "anyone in a job," it's not behavioral enough. Push for specificity. See `references/frameworks.md` (JTBD section) for prompts.

**Output.** A Markdown table:

| # | Segment | Behavioral one-liner | Hire being made | Why this product might fit |
|---|---|---|---|---|

3-5 rows. Show the table to the user before moving on. Ask: *"Anyone missing? Anyone here who shouldn't be?"*

## Step 2 — ICP via constraint funnel

**Method.** Run each Step 1 candidate through a **two-tier constraint funnel**:

- **Hard constraints** — product literally cannot work without these. Failure = dropped from funnel. *Example:* a WordPress-admin product would treat "has admin access to a self-hosted or hosted WP site" as hard — no site = no use case.
- **Friction / soft constraints** — acquirable with motivation. Failure = stays in funnel, annotated with onboarding cost. *Example:* "willing to install one new plugin or connect one external account" — motivated users will cross this; the cost is ~5–10 min and a setup step the product can guide.

For each surviving segment, rank on **fit × reachability × value** (to user, to us). See `references/frameworks.md` (constraint funnel section) for the ranking rubric.

**Pick exactly one bullseye.** The skill refuses to output two co-equal targets — if the user pushes for two, ask which they would pick if forced. That answer is the bullseye; the other is documented in "Not serving in v1."

**Output.** Three artifacts under `## Step 2 — ICP` in the output file:

1. **Bullseye** — one paragraph: who they are + the job they're hiring for + why this product fits them now.
2. **Not serving in v1** — non-empty bullet list with reasons (hard constraint failed / capability gap / priority deferred). Mandatory. If the user can't name anyone they're not serving, ask: *"Then everyone is your customer? What forces you to make a choice?"*
3. **Onboarding cost for the bullseye** — translate any friction the bullseye carries into product or content requirements (e.g., "needs API-key acquisition flow in the install UI").

## Step 3 — Recruitable filter

**Method.** Translate the bullseye into something operational.

Write 5-8 **behavioral** screener questions. Each must:
- Be verifiable in a 5-minute conversation.
- Not lead the participant. ("Do you value AI?" is leading. "What AI tools do you currently pay for?" is not.)
- Probe behavior, not demographic or aspiration. ("Walk me through the last time you signed up for a developer account" beats "Are you technical?")

If the user offers a leading or demographic question, reject it and ask for a re-write. See `references/frameworks.md` (screener rubric) for the quality check.

Name **3 concrete recruitment channels** — specific places with the *why* each is a good filter and a rough cost/lead-time estimate. Also call out 1-2 channels explicitly NOT to use, with reasons (selection bias, wrong audience, etc.).

**Output.** Under `## Step 3 — Recruitable filter`:
- **Screener (behavioral)** — numbered list of 5-8 questions.
- **Recruitment channels** — 3 channels with why-they-fit + cost/lead-time; 1-2 NOT channels.

## Evidence escalation (offered after each step)

At the end of each step, ask:

> "I worked from your supplied evidence and answers. Want me to verify any of these claims against customer feedback, research notes, connected project tools, or public sources? Pick a source you can share, or skip."

Use sources supplied by the user or available through connected tools. If a requested source is unavailable, ask for an export or continue from the supplied material and record that coverage gap.

If the user accepts, perform the lookup, integrate findings, and log it in the output file under `**Evidence escalations performed:**` (top of the file).

Record which sources were actually checked. Keep assumptions distinguishable from verified evidence. If web research is unavailable, continue with the conversation and supplied files.

## Output file

When file writing is available, write to `docs/research/YYYY-MM-DD-primary-user-{topic}.md` in the user's project, or their chosen location. Use today's date and derive `{topic}` from the actual product, feature, or research question. If the user only supplied the skill name or no distinct topic, use `YYYY-MM-DD-primary-user.md`. Otherwise return the same Markdown output in chat so the user can save it. Only report a file as saved after writing succeeds.

If a previous run exists, add `**Supersedes:** docs/research/<previous-file>.md` to the header.

Use this exact template:

```markdown
# {Product} primary user — YYYY-MM-DD

**Supersedes:** (none, or path to previous run)
**Source inputs:** docs/research/INPUTS.md (or "conversational-only")
**Evidence escalations performed:** {list, or "none"}

---

## Inputs at-a-glance

- **Stated primary user:** {verbatim from INPUTS.md, or summary from conversation}
- **Hard constraints:** {bullet list}
- **Friction surfaces:** {bullet list}

---

## Step 1 — Candidate segments

| # | Segment | Behavioral one-liner | Hire being made | Why this product might fit |
|---|---|---|---|---|
| 1 | ... | ... | ... | ... |

---

## Step 2 — ICP

### Ranking after hard constraints

| Rank | Segment | Fit | Reachability | Value to the user and team | Evidence or gap |
|---|---|---|---|---|---|
| 1 | ... | ... | ... | ... | ... |

### Bullseye

{One paragraph.}

### Not serving in v1

- {Segment} — {reason}

### Onboarding cost for the bullseye

- {Friction item} → {product or content fix}

---

## Step 3 — Recruitable filter

### Screener (behavioral)

1. ...

### Recruitment channels

1. **{Channel}** — {why it fits, cost/lead-time}

*Explicitly NOT:* {channel} — {reason}.

---

## Open questions

- {What this run couldn't resolve.}
```

## Guardrails (enforce, don't just mention)

- **Exactly one bullseye** in Step 2. If the user pushes for two, ask the forcing question.
- **"Not serving in v1" non-empty.** If empty, ask the forcing question.
- **Behavioral screener questions only.** Reject demographic and aspirational phrasings; ask for rewrites.
- **`Open questions` section non-empty if anything was uncertain.** Confabulation > honest uncertainty is a failure mode.

## When to load `references/frameworks.md`

- Step 1 — read the JTBD section before generating segments.
- Step 2 — read the constraint funnel and ranking-rubric sections.
- Step 3 — read the screener-rubric section before reviewing the user's questions.
