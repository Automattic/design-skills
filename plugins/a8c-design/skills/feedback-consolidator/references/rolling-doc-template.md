# Rolling feedback document — {{artifact.name}}

**Artifact:** {{artifact.type_label}} — {{artifact.name}}
**Canonical source:** {{artifact.url_or_source_label}}
**Last refreshed:** {{state.last_run}}
**Sources read:** {{sources_read}}
**Refresh method:** {{confirmed_refresh_method}}
**Output:** {{confirmed_output_location}}
**Outcome metric:** {{outcome_metric_summary}}

{{#if coverage_gaps}}
**Coverage gaps:** {{coverage_gaps}}
{{/if}}

---

## Feedback clusters

{{#each clusters}}
### {{this.label}}

{{#each this.items}}
- **{{this.source}}** · {{this.date_or_unknown}} · *{{this.author_or_unknown}}*
  {{this.body}}
  {{#if this.url}}[Source]({{this.url}}){{else}}{{this.source_ref}}{{/if}}
{{/each}}
{{/each}}

---

## Decisions made

| Decision | Approved by | Evidence | Originator | Date | Stakeholders notified |
| --- | --- | --- | --- | --- | --- |
{{#each decisions_made}}
| {{this.decision}} | {{this.approved_by}} | {{this.source_citation}} | {{this.originator}} | {{this.date_or_unknown}} | {{this.notification_evidence_or_gap}} |
{{/each}}

A missing notification record means communication is unconfirmed. Identify superseded decisions and the evidence that changed them. Keep unknown approval authority explicit.

## Decisions pending

| Question | Raised by | Evidence | Date raised | Blocking |
| --- | --- | --- | --- | --- |
{{#each decisions_pending}}
| {{this.question}} | {{this.raised_by}} | {{this.source_citation}} | {{this.date_or_unknown}} | {{this.blocking}} |
{{/each}}

## Data gaps

These are missing signals needed for a decision. Coverage gaps above describe sources that could not be read.

| Gap | Why it matters | Suggested source |
| --- | --- | --- |
{{#each data_gaps}}
| {{this.gap}} | {{this.why}} | {{this.suggested_source}} |
{{/each}}

{{#if data_gaps_empty}}
No data gaps identified in the material reviewed.
{{/if}}

## Related context discovered

**Discovery status:** {{discovery_status_and_scope}}

{{#each discovered_context}}
- **{{this.title}}** · {{this.source_citation}}
  {{this.excerpt}}
{{/each}}

Discovery results are contextual leads. The user can choose which to add as ongoing feedback sources.

## Related data

{{#each related_data}}
- **{{this.label}}** — {{this.source_citation_or_note}}
{{/each}}

{{#if related_data_empty}}
No related data pinned.
{{/if}}

{{#if gate_signal}}
## Gate moment signal

This work may be approaching a continue, refine, or stop decision.

{{#each gate_signal.reasons}}
- {{this}}
{{/each}}

The decisions and data gaps above can feed a decision brief. If `decision-gate-pack` is available, offer it as the next step.
{{/if}}

---

**Publication status:** {{publication_status}}

Use adjust mode to change the selected sources, cadence, destinations, or tracking status.
