# First-run setup

Check available capabilities before proposing integrations. Use the user's supplied feedback immediately when it is sufficient to begin.

| Capability | What it enables | Fallback |
| --- | --- | --- |
| Supplied text or files | Read notes, transcripts, and exported comments | Ask for the feedback to consolidate |
| Project filesystem | Retain manifests, evidence, and rolling documents | Keep the records in chat and offer an export for later sessions |
| Source connectors or web access | Read selected channels, issues, frames, or documents | Accept exports and identify unscanned sources |
| Durable scheduling | Refresh selected active artifacts in the background | Manual refresh when the user provides new material |
| Destination write tools | Update an external canvas, document, or draft | Return Markdown in chat or a local file |

Describe what can be done in this session in one short paragraph. For example, explain that the pasted transcript can be consolidated now and that live comments would require a connected source or an export.

Avoid setup instructions specific to another agent's settings screen. When the user wants to connect a tool, use the current product's available connection flow or ask them to provide an export.

Move into setup once an artifact and at least one source are available. An empty source list is a request for input, not a successful scan.

## Scheduling check

Before creating a task, establish whether scheduled runs can read the stored manifest and retained evidence, access the selected connectors, and write the chosen output. Capture the user's cadence and timezone. Record the actual task ID after creation succeeds. Keep refresh manual if a prerequisite is unavailable.

For a shared task, use the scheduler's supported recurrence and dispatch all due active artifacts. Choose a recurrence that can honor the shortest requested cadence. If the scheduler cannot represent the requested cadence, ask the user to choose one it supports. Avoid separate tasks that scan the same artifact twice.

## Publishing check

The user chooses where feedback is published. Confirm the destination before the first write. Store its returned ID so later refreshes update the same document. If an external write fails, keep the local or in-chat result and report that the external copy is pending.

The user can ask to recheck capabilities at any time. Recheck previously unavailable sources when they request a refresh so a past connection failure does not permanently exclude them.
