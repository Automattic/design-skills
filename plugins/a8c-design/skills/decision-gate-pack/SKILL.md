---
name: decision-gate-pack
description: "Assembles a structured decision brief for a design POC at the kill/continue/refine moment — before it transitions from exploration to a ship track. Use when a designer says 'run the decision gate pack', 'assemble the gate pack', 'ready for a gate decision', 'should we continue with [project]', or when feedback indicates a gate decision is due. Also use when a designer asks 'show my gate packs' or 'what packs are open'."
---

# Decision Gate Pack

Assemble a structured brief for a decision-maker at the moment a design
POC is ready for a kill / continue / refine call — before it moves from
exploration to a ship track. The brief surfaces what was learned, the
user signal, key decisions made, what it cost to get here, alternatives
considered, and the designer's recommendation. The decision-maker walks
in with context instead of chasing it.

The skill runs in three modes.

| Mode     | Triggered by                                                              |
|----------|---------------------------------------------------------------------------|
| Assemble | "run the decision gate pack for X", "assemble the gate pack", gate signal from a feedback summary, "ready for kill/continue/refine on X" |
| Review   | "show my gate packs", "what packs are open", "status of gate pack for X" |
| Archive  | "we shipped X", "kill X", "archive the gate pack for X"                   |

## Determining the mode

1. If the user is naming a project and asking to produce or run the pack, it's **assemble**.
2. If the user is asking what packs exist or what state they're in, it's **review**.
3. If the user is confirming a project has shipped, been killed, or is no longer active, it's **archive**.
4. If ambiguous, ask one clarifying question — do not guess.

Use `memory/decision-gate-pack/` in the user's project as the default storage location, with `packs/` and `docs/` subdirectories. Honor an alternative location the user chooses. Create these folders when file writing is available. If files cannot be read or written, work from records the user supplies and return the brief or updated manifest in chat. Explain that review and archive modes can cover only records available in that session.

---

## Assemble mode

### Step 1 — Gather inputs

Ask for the following if not already provided:

- **Project name** — what is this POC called?
- **Stage, start date, and designer** — what stage is the POC in, when did it start, and whose name should appear on the brief? Record unknown fields explicitly.
- **Feedback summary** — a file, pasted notes, research summary, or connected document, if available.
- **Decision log** — an existing project or initiative decision log, if available. Ask for its file, URL, or pasted content.
- **Decision-maker** — who is this brief for? (name or role — e.g. "product lead", "review panel")
- **Output destination** — Markdown in chat, a file in their project, or a document/draft post in a connected tool?

Echo inputs back and confirm before proceeding.

### Step 2 — Pull structured sources

Run these in parallel:

**From the feedback summary** (if provided):
- Feedback clusters → section 2 (What we learned)
- Quantitative and qualitative signal, data gaps → section 3 (User signal)
- Decisions made table → section 4 (Key decisions made)
- Decisions pending table → section 4 (Open questions)
- Outcome metric → section 1 (What this was trying to achieve)

**From the decision log** (if provided):
- Read the supplied file or use the connected document tool available in this agent. If the document cannot be accessed, ask for its contents or record the coverage gap. Filter to rows relevant to this POC or design workstream.
- Merge with feedback-summary decisions — remove exact duplicates, keep both if they cover different scope (initiative-level vs. artifact-level).

**If neither source exists:**
- Note the coverage gap. Proceed to Step 3 and rely on designer-provided inputs only.

### Step 3 — Prompt for designer inputs

The following cannot be assembled from sources alone. Ask the designer directly, one question at a time:

1. **Goal and hypothesis** — "What was this POC trying to achieve? What hypothesis were you testing?"
2. **Outcome metric** — "Is there a metric you'll use to know if this succeeded? Even a rough one." (Skip if the feedback summary supplies a defined metric. If it says the metric is undecided, ask.)
3. **Cost** — "Roughly how much time has gone into this? Any engineering involvement or dependencies created?"
4. **Alternatives** — "What other approaches did you explore or rule out, and why?"
5. **Recommendation** — "What's your call — kill, continue, or refine? And the main reason in one sentence."
6. **Review alignment** — "Does this need a wider cross-functional decision, or can the named decision-maker resolve it through the usual design review?"

If the designer is in a hurry, accept short answers — the brief can note "to be expanded" on any field. Do not block assembly on incomplete inputs.

### Step 4 — Assemble the brief

Render the brief using `references/brief-template.md`. Populate every
section from the sources pulled in Step 2 and the designer inputs from
Step 3.

Rules:
- The brief has two recommendation surfaces. **"The ask"** at the top is a one-sentence TL;DR for skimmers, plus the specific decision or input being requested. **Section 7** contains the full reasoning, primary evidence, and kill / continue / refine sub-sections with next steps. Both are required — do not collapse them into one.
- Recommendation goes first, not last.
- Data gaps are first-class — surface them as prominently as signals that exist.
- Decision rationale: include the "why" in parentheses when stated or clearly implied in the source. One sentence only. Never fabricate.
- Notified stakeholders: flag ⚠️ when a decision cannot be confirmed as communicated. Never silently omit.
- Quality bar for decisions: aim for 3–8 decisions in the table. More than 12 likely includes noise.

Show the assembled brief to the designer for review before writing anywhere.

### Step 5 — Write output

After designer confirms:

- When file writing is available, write the brief to `memory/decision-gate-pack/docs/YYYY-MM-DD-<slug>.md` in the chosen project location (e.g. `2026-12-08-checkout-redesign.md`). Use the assembly date. If another pack already exists at that path, add a numeric suffix to preserve both. When working in chat, return the complete Markdown brief.
- If the user chose a connected blog or WordPress site, use its available tool to create a draft on that site. Record the returned URL and draft status.
- If the user chose a connected document tool, such as Linear, create the document in the specified project or location. If the integration is unavailable, return the Markdown brief and explain that the external copy is pending.
- Save a manifest to `memory/decision-gate-pack/packs/<slug>.yaml` when file writing is available, or return it in chat. Record only confirmed saved paths and returned URLs. A later gate pass for the same project updates this manifest to point at the latest brief while retaining earlier brief files.

### Step 6 — Notify (optional)

If the user wants to notify the decision-maker, use their chosen connected messaging tool and recipient after they confirm the message. If messaging is unavailable, draft a one-line summary and link for the user to send.

---

## Review mode

Read the available records in `memory/decision-gate-pack/packs/`, or the records supplied in chat. If none are available, say so and ask the user to supply them. Group by status
(open first). For each pack show: project name, recommendation, decision-maker,
output destination, date assembled. Format as a short table in chat — not a file.

---

## Archive mode

Update the available pack manifest: set `status` to `shipped`, `killed`, or
`archived`. Note the outcome in one sentence if the designer provides it.
When file writing is unavailable, return the updated manifest for the user to save. Retain the previous brief files.

---

## Pack manifest schema

Saved at `memory/decision-gate-pack/packs/<slug>.yaml`.

```yaml
slug: checkout-redesign
name: "Checkout redesign"
status: open                       # open | shipped | killed | archived
recommendation: continue           # continue | kill | refine | pending
decision_maker: "Product lead"
output_path: "memory/decision-gate-pack/docs/2026-12-08-checkout-redesign.md" # null for chat
output_published: null             # or {type: document, url: <returned URL>, status: saved}
feedback_summary: null             # supplied file or URL, if used
decision_log: null                 # supplied file or URL, if used
date_assembled: "2026-12-08"
assembled_by: "Designer name"
outcome: null                      # filled on archive
```

---

## Optional integrations

**Feedback summaries** can come from notes, transcripts, research reports, or another feedback tool. They can supply findings, decisions, data gaps, and an outcome metric. The designer can also provide those inputs directly.

**Decision logs** can be project files, pasted tables, or documents in connected tools such as Linear. Use any initiative-level decisions that complement the feedback summary.

**Review forum** means the person or group the user's organization uses for cross-functional decisions. Section 8 records whether that wider review is needed and why.

---

## Reference files

- `references/brief-template.md` — the exact structure of the output brief
