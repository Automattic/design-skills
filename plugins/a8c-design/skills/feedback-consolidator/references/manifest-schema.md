# Tracking records

Use separate records for tracking intent, runtime state, and retained evidence. Paths are relative to the user's project or chosen working folder.

| Record | Purpose |
| --- | --- |
| `artifacts/<slug>.yaml` | Selected sources, destinations, and cadence |
| `state/<slug>.yaml` | Cursors, last refresh, and gate status |
| `items/<slug>.json` | Retained evidence used by clusters and decisions |
| `docs/<slug>.md` | The rolling feedback document |

These live under `memory/feedback-consolidator/` by default. In a session without file persistence, retain the same information in the conversation and offer it for export. Resume from user-supplied records when needed.

## Artifact manifest

```yaml
slug: checkout-redesign
name: "Checkout redesign"
type: other
url: null
status: active                 # active | paused | shipped | archived
sources:
  supplied:
    - id: design-review-notes
      label: "Design review notes"
      path: null               # file path, or null for supplied chat text
  slack:
    channels: []
    search_terms: []
  linear:
    projects: []
    issues: []
    initiatives: []
  github:
    prs: []                    # full PR URLs or owner/repo + PR number
    issues: []
  figma:
    urls: []
  meetings:
    urls: []
    search_terms: []
    scopes: []
  web:
    urls: []
  discovery:
    enabled: false
    scopes: []
    search_terms: []
output:
  path: null                   # null for chat, otherwise confirmed project path
  publish_to: []               # confirmed destinations with returned IDs
refresh:
  schedule: manual
  timezone: null
  task_id: null                # actual scheduler ID after creation succeeds
outcome_metric: null
related_data: []                # entries with label and url or note
gate_signal:
  enabled: true
  stage: exploration           # exploration | pre-ship | shipped
```

Each `publish_to` entry identifies its type, target, returned document ID, URL when available, and last publication status. Supported examples include `slack-canvas`, `linear-doc`, and another connected document or blog destination. A source connector's read access does not imply destination write access.

## Runtime state

```yaml
slug: checkout-redesign
last_run: null                 # confirmed rolling-document update
successful_refresh_count: 0    # increment once per completed run with readable feedback
last_completed_run_id: null    # reuse a run ID when retrying the same refresh
cursors: {}                    # per source; advance after retaining its evidence
raw_item_ids: []
decision_count: 0
data_gap_count: 0
gate_signal_fired: false      # signal already added for this artifact
gate_signal_reasons: []       # retain the original reasons while the decision is pending
discovered_context:
  seen_ids: []
  items: []
publication_status: []          # destination IDs and last result
```

A failed source retains its previous cursor. A failed external publication is recorded in `publication_status` and retried using the same destination ID. The local document and successfully read evidence can still be retained.

## Retained items

```json
[
  {
    "id": "supplied::design-review-notes::item-1",
    "source": "Design review notes",
    "author": "Reviewer",
    "date": null,
    "body": "The primary action is hard to distinguish.",
    "url": null,
    "source_ref": "Design review notes, item 1",
    "raw": {}
  }
]
```

Use a connector's stable item ID when available. For supplied material without IDs, assign an item number on first ingestion and retain the mapping to the source label and passage. Match a repeated passage from the same source to its retained item before assigning a new ID. A changed passage updates the existing item when the source provides a matching ID or clear location. Ambiguous matches remain separate and are noted for review.

Do not invent an author, date, permalink, approval, or notification. Use null or an explicit unknown value and identify the supplied source. Preserve existing source IDs across refreshes.

## Existing records

Treat meeting or web source fields in older manifests as selected sources. Missing optional fields use the defaults above. Legacy auto-discovery settings require the user's explicit discovery scopes before searching. A stored cadence without a confirmed task ID stays manual until scheduling is configured.

If a state file exists without retained items, use the existing rolling document to recover only the evidence it contains and record the missing-history gap. Keep prior decisions visible. Request the original source or an export when exact evidence is needed.

## Slugs

Lowercase the name, replace punctuation and spaces with hyphens, trim leading and trailing hyphens, and limit to 48 characters. Reuse an existing slug when the user is refreshing that artifact. Add a numeric suffix only for a genuinely different artifact with the same derived name.
