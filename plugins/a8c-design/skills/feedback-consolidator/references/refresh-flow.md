# Refresh flow

Read the current manifest, state, retained evidence, and rolling document before refreshing. Fill the output template from evidence that was actually available. The template is a Markdown structure for the agent to populate.

## 1. Scope

For a manual refresh, process the artifact the user named and the material they supplied. For a confirmed scheduled run, process active artifacts whose non-manual cadence is due in the configured timezone. Skip paused, shipped, and archived artifacts.

Use only configured sources. When prior records are unavailable, explain the missing history and work from the available material. Preserve an accessible prior rolling document while its source history is being recovered.

## 2. Source adapters

Extract feedback items with `id`, `source`, `author`, `date`, `body`, `url`, `source_ref`, and optional `raw` metadata. The retained body holds the relevant passage in full. Short excerpts in the rolling document must preserve the evidence behind the finding.

### Supplied text and files

Read the supplied material in full. Preserve speaker attribution and mark unknown dates or authors explicitly. Use a stable source label and item ID as described in `manifest-schema.md`. A repeated export of the same feedback must not create new items merely because its filename changed. Ask about ambiguous source identity when it affects deduplication.

Use a file, message, or transcript-section reference when there is no permalink. Avoid manufacturing a URL for offline evidence.

### Slack

Read the channels selected in `sources.slack.channels`. Search for the artifact URL, name, or configured terms within that scope. Use source message IDs and timestamps for cursors, and account for edits when the tool exposes them.

### Linear

Read the issues, projects, and initiatives explicitly selected by the user. Collect their relevant comments and status changes. Use stable comment IDs and timestamps, including edits when available. Wider project discovery uses the separate discovery setting below.

### GitHub

Use an available connector, CLI, or accessible page for the selected repository and PR or issue. Include PR discussion comments, inline review comments, and review summaries when the tools support them. Report omitted surfaces as coverage gaps. Keep repository and comment IDs in item IDs so comments from separate repositories remain distinct.

### Meeting transcripts

Read the selected transcript or the results from a user-configured meeting search scope. Preserve speakers and timestamps. Use segment IDs when available. Otherwise retain a stable mapping to the source and passage. Ask for an export when only a truncated transcript is available and the remainder cannot be retrieved. Record the unreviewed portion as a coverage gap.

### Figma

Read comments for the selected file or frame when supported, or accept an exported comment file. Check access on each requested refresh. A previous connection failure does not permanently disable this source.

### Web and WordPress

Read the selected pages and relevant comments when accessible. A sign-in page is an access gap even if the request returned a successful HTTP status. Retain the page or comment's stable identity, date, and URL. Avoid marking inaccessible sources as read.

### Optional related-context discovery

Run discovery only when `sources.discovery.enabled` is true and explicit `scopes` are present. Search only those sites, repositories, projects, or workspaces for the configured terms or artifact name.

Store discovered context separately from direct feedback. Record a stable ID, title, source URL or reference, date if known, and short excerpt. Compare against `state.discovered_context.seen_ids` to identify new discoveries. Propose discoveries to the user before adding them to ongoing sources. With discovery disabled, say it was disabled rather than reporting a completed search with no results.

---

## 3. Deduplication

Merge each item by stable ID into the retained evidence.

- An identical retained item is skipped.
- An existing item with changed content is updated. Revisit the affected cluster, decision, or pending question and preserve a source-linked record when it changes an earlier conclusion.
- A new item is retained and clustered. Match repeated supplied passages before assigning IDs.

Derive `raw_item_ids` from the retained items. On a retry, load those items even if state was not fully saved. Decisions are keyed to their supporting evidence so retrying the same material does not append another copy.

---

## 4. Clustering

Group new items into named clusters based on topic similarity. Use these heuristics in order:

1. **Exact topic tag** — if Linear comments have a label, or Slack messages use a thread subject.
2. **Keyword proximity** — items mentioning the same component, field name, or user action belong together.
3. **Sentiment anchor** — "this is confusing / unclear / broken" clusters separately from "this is good / works well."
4. **Ungrouped** — items that don't fit an existing cluster go into a temporary "Uncategorised" cluster. After 3+ items accumulate there with a shared topic, promote to a named cluster.

Cluster names should be terse noun phrases (e.g. "Attribute naming confusion", "Competitive research", "Performance – slow load on mobile").

Merge new items into existing clusters from prior runs where the topic matches. Keep established cluster names where the topic still fits. Revisit affected clusters when evidence is edited. Sort known dates chronologically and label undated items explicitly.

---

## 5. Decision detection

Scan each new item's `body` for decision language. Triggers:

- Explicit: "we decided", "agreed to", "going with", "shipping", "won't fix", "closing as", "approved"
- Implicit: "locking this in", "let's go with", "final call", "not doing X", "parking this"
- Status changes in Linear: issue moved to `Done`, `Cancelled`, or `Won't Fix`

For each detected decision, extract:

| Field | How to populate |
| :---- | :---- |
| `decision` | The agreed outcome (paraphrase if needed for clarity) |
| `approved_by` | The message author if they have approval authority; otherwise "unclear — see source" |
| `source_url` | Direct permalink to the message or comment |
| `originator` | Who first raised the question (trace thread if possible) |
| `date` | Date of the decision message |
| `notified` | `true` if there's a subsequent message confirming stakeholders were told; `false` + ⚠️ otherwise |

**"Notified stakeholders" detection:** look for a follow-up message in the selected sources confirming notification. A cross-post must be accessible within the configured scope. If found, set `notified: true` and `notified_url` to the follow-up permalink. If not found, set `notified: false` — surface as ⚠️ in the rolling doc.

Add to `decisions_made` in the rolling doc. Keep prior decisions visible. When new evidence reverses one, label the earlier decision as superseded and link it to the later evidence.

---

## 6. Pending decision detection

Flag items that raise a question without resolving it:

- "what should we do about X?", "has anyone decided on Y?", "do we need Z?"
- A Linear comment marked as a question or with no reply for > 48 hours
- Conflicting signals: two items in the same cluster assert opposite things

For each, extract: question text, who raised it, source URL, date raised, and what it's blocking (infer from context if possible).

Add to `decisions_pending`. Remove an item from pending if a matching decision is detected in a later run.

---

## 7. Data gap detection

A data gap is missing quantitative or qualitative signal needed to resolve a pending decision. Distinct from a coverage gap (missing source).

Detect data gaps when:

- A pending decision question references a metric, feature, or behaviour that hasn't been validated with usage data (e.g. "should we show X?" with no analytics cited)
- A `related_data` entry is referenced in a comment but the linked source returns no data or 404
- The manifest has `outcome_metric: null`
- A cluster contains the phrase "we don't have data on this", "need to check analytics", "hasn't been pulled yet"

For each gap, produce:

| Field | Content |
| :---- | :---- |
| `gap` | What's missing (e.g. "Usage rate of 'Show on product page' attribute") |
| `why` | Which pending decision it's blocking |
| `suggested_source` | Where to get it (the user's analytics, support records, research, or another identified source) |

---

## 8. Gate moment evaluation

Evaluate whether to fire the gate signal. Fire if ALL of the following are true:

1. `gate_signal.enabled: true` in the manifest
2. `gate_signal.stage` is `exploration` or `pre-ship`
3. `gate_signal_fired` in state is `false` and there is no recorded continue, refine, or stop decision that resolves the gate
4. At least ONE of:
   - 3 or more decisions have been made (project is converging)
   - 1 or more pending decisions with known dates have been open for > 7 days without resolution
   - The outcome metric is still null after 5+ successful refresh runs, counted in `state.successful_refresh_count`
   - A Linear issue in scope has moved to a status that implies readiness to ship (e.g. "In Review", "Ready for QA")

On the first trigger, include the gate signal section with the specific conditions that triggered it. After the document is saved or returned, store those reasons as `state.gate_signal_reasons` and mark `state.gate_signal_fired: true`.

On subsequent refreshes, keep the section visible with the stored reasons while the gate is enabled and the decision is pending, even if the original trigger no longer applies. For older state with a fired signal and no stored reasons, recover them from the prior document if available. Otherwise, state that the gate is pending and the original reasons are unavailable. Remove the section when the evidence records a continue, refine, or stop decision that resolves this gate, when the stage is `shipped`, or when the user disables the signal.

---

## 9. Save results and state

1. Render `references/rolling-doc-template.md` from the merged evidence. Show sources read, coverage gaps, decisions, pending questions, and data gaps. Render the manifest's outcome metric with its label, target, baseline, and source when available. If it is null, show "Undecided". Link to evidence when a real URL exists and use `source_ref` otherwise.
2. Save or return the rolling document and retain the evidence items. Keep the previous version recoverable while writing updates when the environment supports it.
3. Persist updated state last. Advance each successful source cursor only for evidence retained in this run. Use the scheduler invocation ID or assign and retain a run ID for a manual refresh. Increment `successful_refresh_count` once per completed run with readable feedback and set `last_completed_run_id`. Reuse that ID on retries and skip the increment when it already matches. Retain cursors for failed sources. Derive decision and gap counts from the resulting document.
4. Update configured external destinations using their stored IDs. If a new destination's creation is uncertain after a timeout, check whether it exists before creating another. Record success or failure per destination. A publication failure leaves the valid local or in-chat document available for a later retry.
5. In a session without file persistence, return the rolling document and retain the records in the conversation. Offer exportable records when the user needs to resume elsewhere. Explain the scope of any recovered history.

A refresh where every selected source is inaccessible produces a coverage report. Preserve the prior evidence and decisions and leave successful-refresh counts and source cursors unchanged.

## 10. Run summary

After a successful saved-file or external update, give a short summary with the artifact name, new or updated items, sources read, decisions, pending questions, and the actual output location. In chat-only mode, include the rolling document itself.

If no new feedback was found, distinguish that from an unavailable source. Mention a gate signal when one was added. Report publication or scheduling gaps explicitly so a useful local result is not mistaken for a successful external update.
