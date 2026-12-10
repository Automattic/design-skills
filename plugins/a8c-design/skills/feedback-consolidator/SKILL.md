---
name: feedback-consolidator
description: "Consolidates feedback on a design artifact from supplied notes, transcripts, files, or connected Slack, Linear, GitHub, Figma, and meeting tools. Maintains a rolling document with feedback clusters, decisions made and pending, evidence links, and data gaps. Use when someone says 'consolidate feedback', 'track comments on X', 'refresh feedback', 'what are you tracking', 'stop watching X', or 'where did we land on X'. Supports manual refresh, with optional scheduling and publishing when the agent has those capabilities."
compatibility: "Works from supplied text or files. Connected sources, filesystem persistence, scheduling, and external publishing are optional."
---

# Feedback Consolidator for Designers

Maintain a rolling feedback document for a design artifact. The artifact can be a Figma frame, prototype, pull request, staging URL, document, or another piece of work. Collect feedback into named clusters, distinguish decisions from open questions, and keep the evidence behind every finding.

Start with the sources the user supplies or chooses. Return Markdown in chat by default. File storage, connected sources, scheduling, and publishing extend this workflow when available.

Resolve `references/` paths from the installed skill folder. Store generated records in the user's project or a location they choose.

## Modes

| Mode | Trigger |
| --- | --- |
| First-run | No existing records or prior setup in the conversation |
| Setup | A new artifact or set of feedback to consolidate |
| Refresh | New material, a request to refresh, or a confirmed scheduled run |
| Adjust | Change sources, cadence, destinations, or tracking status |
| Status | Show tracked artifacts and the latest coverage |

Use the existing records to distinguish setup from adjust. Ask one clarifying question when the artifact or requested change is unclear.

## Storage and resuming

With filesystem access, use this project-relative layout or the user's chosen equivalent.

```text
memory/feedback-consolidator/
  artifacts/<slug>.yaml   # intent, sources, output, cadence
  state/<slug>.yaml       # cursors, counters, last refresh
  items/<slug>.json       # retained evidence for later refreshes
  docs/<slug>.md          # rolling document
```

Create directories when writing the first records. The manifest describes what to track. State records what actually happened. Retained items preserve the evidence behind previous clusters and decisions.

Without file persistence, use the records and feedback available in the conversation. Return the rolling document in chat. If the user wants to resume in a new session, offer the manifest, state, and retained items as text or downloadable files. Ask for those records when needed. Explain any missing history. Only report a file, scheduled task, or published document as created after the tool confirms it.

Read `references/manifest-schema.md` for the record formats.

## First-run

Read `references/plugin-setup.md` and check the capabilities available in this session. Accept supplied notes or exports when integrations are unavailable. Explain the specific coverage that a requested but unavailable source would have provided, then proceed from the material available.

## Setup

Follow `references/interview-flow.md`. Capture the artifact name, selected sources, optional outcome metric, destination, and requested cadence. Reuse answers already given.

1. Save or retain the manifest using `references/manifest-schema.md`.
2. Start with `refresh.schedule: manual` and `output.publish_to: []`.
3. If the user requests scheduled refreshes, check whether this agent can create durable tasks with access to the selected sources and stored records. Confirm the cadence and timezone, then create the task using the available scheduling tool. Record its returned ID. If this capability is unavailable, retain manual refresh and explain the limitation.
4. If the user requests external publishing, confirm the destination and use an available connected tool. Record the returned document ID for updates. Reuse an existing destination when the user supplies one.
5. Run the first refresh.

The manifest's requested cadence alone does not create background execution. Explain what will run automatically and what the user must request manually.

## Refresh

Read `references/refresh-flow.md` for adapters, deduplication, clustering, decision detection, and gate signals.

1. Load the named artifact's manifest, retained evidence, and state. A scheduled run processes only active artifacts due under a confirmed schedule.
2. Read supplied feedback and selected connected sources. Report what was accessible this run.
3. Merge new or edited evidence by stable ID. Keep existing decisions and clusters unless later evidence changes them. Preserve the earlier rationale when a decision is superseded.
4. Render `references/rolling-doc-template.md`. Cite real links or identify the supplied file, message, or transcript section for offline evidence.
5. Return the document in chat or save it at `output.path`. Update only configured external destinations and record publication failures separately from the local result.
6. Persist the retained items and updated state after the document is saved. Advance each source cursor only for evidence successfully retained. Retries reuse stable IDs and must not duplicate evidence or decisions.

If history or state is unavailable, say that the refresh covers only the supplied material. Never describe an unperformed scan as complete.

## Adjust

Change the relevant field in the selected artifact's manifest.

- Add or remove a supplied file, transcript, channel, issue, project, or URL in `sources`.
- Enable related-context discovery only for scopes the user selects in `sources.discovery.scopes`.
- Change `refresh.schedule` only after the actual scheduled task has been created or updated. Selecting on-demand refresh removes the artifact from scheduled scope. Remove a shared task only when no other tracked artifacts use it.
- Add or remove an external destination in `output.publish_to`. Keep the same destination IDs on refresh.
- Pause tracking with `status: paused`. Mark shipped or archived work appropriately. Scheduled runs skip these statuses.
- Rename the display name while retaining its stable slug and source IDs.
- Add, change, or remove `related_data` entries using a label, link, or note.
- Record a confirmed stakeholder notification with its evidence when the user supplies it.

Confirm the change in one sentence and save or return the updated manifest. Rescan when the user requests it. If several artifacts could match, ask which one they mean.

## Status

Read the stored manifests, or the records available in the conversation. Show a short table with artifact name, status, last refresh, sources covered, output location, and whether a real schedule is active. Explain when only the current session's records are available.

## Optional integrations

Use the read, search, and write tools that the current agent actually exposes. Tool names vary by agent.

- **Supplied text and files** provide a complete manual workflow. Keep source labels and author/date information when present.
- **Slack** supplies feedback from the channels selected by the user. Canvas publishing requires a corresponding write capability.
- **Linear** supplies comments from selected issues, projects, and initiatives. Document publishing is optional.
- **GitHub** supplies issue, PR discussion, and review comments through a connector, CLI, or accessible page.
- **Figma** supplies comments for the selected file or frame when supported. Accept comment exports otherwise.
- **Meeting tools** such as Fireflies and Granola supply selected transcripts or searches within a user-chosen scope. Accept exported transcripts.
- **Web or WordPress** supplies selected pages and comments when accessible.

Related-context discovery is optional and limited to configured scopes. Propose relevant discoveries to the user before adding them as ongoing feedback sources.

## Reference files

- `references/plugin-setup.md` for capabilities and first-run behavior.
- `references/interview-flow.md` for setup and scheduling choices.
- `references/manifest-schema.md` for persistent and in-chat records.
- `references/refresh-flow.md` for evidence processing and recovery.
- `references/rolling-doc-template.md` for the output structure.
