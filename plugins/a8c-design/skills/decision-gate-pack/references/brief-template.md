# Decision Gate Pack — {{project.name}}

<!-- Fill fields from supplied evidence. Replace missing evidence with an explicit gap. Link only to sources the user supplied or the agent accessed. -->

**Stage at assessment:** {{project.stage}} → kill / continue / refine
**Date assembled:** {{date}}
**Assembled by:** {{designer.name}}
**Decision needed from:** {{decision_maker.name_or_role}}

---

## The ask

> **{{KILL / CONTINUE / REFINE}}** — {{one sentence stating the recommendation and the single most important reason for it.}}

*What we're asking for: {{the specific input or decision needed from the reader, and any time constraint.}}*

*(TL;DR for skimmers — full reasoning, evidence, and next steps in [section 7](#7-recommendation).)*

---

## 1. What this was trying to achieve

| | |
|---|---|
| **Goal** | The outcome this work was set up to deliver — not what was built, but what success looks like for the user or the business. |
| **Hypothesis** | The assumption being tested during exploration. |
| **Outcome metric** | {{metric.label}} — target {{metric.target}}, baseline {{metric.baseline}}. [Source]({{metric.source_url}}) |
| **Initiated** | {{project.start_date}} |

> If the goal was not defined at the start, note that here. A missing goal is itself a signal.

---

## 2. What we learned

The 3–5 most important things discovered during exploration. Findings only — save the interpretation for the recommendation.

- {{finding_1}}
- {{finding_2}}
- {{finding_3}}

*Source: {{feedback_summary.citation_or_gap}} — findings {{cluster_names}}.*

---

## 3. User signal

Quantitative signal first, qualitative second. Data gaps flagged explicitly — a missing signal is as important as one that exists.

### Quantitative
| Signal | Value | Source | Date |
|--------|-------|--------|------|
| {{signal_1.label}} | {{signal_1.value}} | [link]({{signal_1.url}}) | {{signal_1.date}} |
| {{signal_2.label}} | {{signal_2.value}} | [link]({{signal_2.url}}) | {{signal_2.date}} |

### Qualitative
- **Dogfood / internal:** {{summary of internal usage feedback}}
- **Support signal:** {{support ticket volume or themes, if available}}
- **Research:** {{any user research conducted, linked}}

### Data gaps
These signals were needed but not available at the time of this assessment:

| Gap | Why it matters | Where to get it |
|-----|---------------|-----------------|
| {{gap_1}} | {{why_1}} | {{source_1}} |

> ⚠️ If critical data gaps remain unresolved, name them in the recommendation section.

---

## 4. Key decisions made

The decisions that shaped this work. Full provenance so the decision-maker can trace the rationale without chasing it.

| Decision | Approved by | Source | Originator | Date | Stakeholders notified |
|----------|-------------|--------|------------|------|----------------------|
| {{decision_1}} | {{approved_by_1}} | [link]({{source_url_1}}) | {{originator_1}} | {{date_1}} | {{✅ link / ⚠️ not confirmed}} |
| {{decision_2}} | {{approved_by_2}} | [link]({{source_url_2}}) | {{originator_2}} | {{date_2}} | {{✅ link / ⚠️ not confirmed}} |

### Open questions
These questions were raised but not resolved before this assessment:

| Question | Raised by | Date | Blocking |
|----------|-----------|------|---------|
| {{question_1}} | {{raised_by_1}} | {{date_1}} | {{what_it_blocks_1}} |

*Sources: {{feedback_summary.citation_or_gap}} — decisions made and decisions pending sections. Cross-reference any supplied project or initiative decision log as {{decision_log.citation_or_gap}} for decisions that span beyond the artifact.*

---

## 5. What it cost to get here

Not an audit — a realistic picture of investment so the decision-maker can weigh continuation against what's already been spent and what continuing would require.

| | |
|---|---|
| **Time invested** | {{rough estimate: designer weeks, eng involvement if any}} |
| **Dependencies created** | {{other teams or projects that are now relying on this direction}} |
| **Cost to unwind** | {{what would need to be reversed or communicated if killed}} |
| **Cost to continue** | {{what the next phase requires to move to a ship track}} |

---

## 6. Alternatives considered

What other approaches were explored or ruled out, and why this direction was chosen. If no alternatives were explored, say so — that is itself relevant context.

| Alternative | Why considered | Why not pursued |
|-------------|---------------|-----------------|
| {{alt_1}} | {{reason_considered_1}} | {{reason_rejected_1}} |
| {{alt_2}} | {{reason_considered_2}} | {{reason_rejected_2}} |

---

## 7. Recommendation

**{{KILL / CONTINUE / REFINE}}**

{{2–4 sentences. State the recommendation, the primary evidence behind it, and what it means for next steps. Be direct — the decision-maker is reading this to make a call, not to be walked through the thinking again.}}

### If CONTINUE
- Proposed ship track: {{what moves into planning and on what timeline}}
- Success metric to track: {{outcome_metric, and how/when it will be measured}}
- Risks to flag: {{anything that could derail the ship track}}

### If REFINE
- What changes: {{the specific hypothesis, scope, or approach being revised}}
- Why this direction rather than kill: {{the signal that makes iteration worth it}}
- Revised outcome metric or timeline: {{if applicable}}

### If KILL
- What was learned that carries forward: {{the valuable signal or decision that future work can build on}}
- What to communicate and to whom: {{teams or stakeholders who need to know}}

---

## 8. Does this need wider review?

| | |
|---|---|
| **Recommended path** | Design review → quality check only / Escalate to the named review forum |
| **Reason** | {{why wider review is or is not needed for this decision}} |
| **Cross-functional dependencies** | {{any product, engineering, or other teams whose input is needed}} |

---

*Assembled using the Decision Gate Pack. Upstream source: {{feedback_summary.citation_or_gap}}. For questions about this assessment, contact {{designer.name}}.*
