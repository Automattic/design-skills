# Setup interview

Ask only for missing information, using conversational questions. Reuse the artifact name, sources, and output choices the user has already supplied.

## 1. Identify the artifact

Capture a short name and its canonical URL if one exists. A frame URL, pull request, staging page, document, or uploaded prototype may identify the work. Use `type: other` when the type is unclear. The artifact URL identifies the work; it does not imply access to comments or permission to publish a summary anywhere.

If the user provides only a feedback file, ask what work the feedback concerns when that is unclear from its contents. A canonical URL can be null.

## 2. Choose sources

Ask which feedback to include. Accept pasted notes, uploaded files, exported comments, transcripts, or selected connected sources.

For connected sources, capture the specific channel, issue, project, repository, frame, page, or meeting. For searches, confirm the workspace or scope. Use the tool's identifiers when it returns them. Preserve the user-provided label for supplied material.

For supplied files, assign a stable `id` and `label`. On later refreshes, reuse that ID for an updated version of the same source. Distinguish author names, dates, and quoted feedback from summaries supplied by the user.

If a selected source is inaccessible, ask for an export or continue with the sources available. Record the coverage gap in the output.

## 3. Capture an optional outcome metric

Ask whether there is a signal that will show the work succeeded. Store its label, target, baseline, and source when available. Use `outcome_metric: null` if it is undecided. This becomes a data gap rather than an invented measure.

## 4. Choose the output

Return the rolling document in chat unless the user chooses a file or connected destination.

For files, use `memory/feedback-consolidator/docs/<slug>.md` in the user's project, or their chosen location. For an external destination, confirm the channel, project, site, or document. Save the returned destination ID and update that same destination on later refreshes.

An inaccessible destination leaves publishing pending. Preserve the usable Markdown output and explain the gap.

## 5. Choose the refresh method

Manual refresh is available whenever the user supplies more feedback or asks for a fresh scan of connected sources. Start with `refresh.schedule: manual`.

If the user requests automatic refreshes, confirm the cadence and timezone and check the scheduling capability described in `plugin-setup.md`. Use the scheduler's supported representation for that cadence. Record `refresh.schedule`, `refresh.timezone`, and `refresh.task_id` only after the task is confirmed. Explain any unsupported request and offer manual refresh.

On resume, use a stored task ID to inspect or update the existing task. A manifest claiming a schedule without a matching task is a coverage gap, not evidence that monitoring is running.

## 6. Related-context discovery

Keep discovery disabled unless the user asks for it. If requested, capture the specific sites, repositories, projects, initiatives, or workspaces to search in `sources.discovery.scopes`.

Discovery results are contextual leads. Show their source and why they may matter. Ask before adding them as ongoing sources.

## 7. Check access and start

Read the supplied material or check access to the selected connected sources. Report the scope in plain language, including output destination, manual or scheduled refresh, and any inaccessible sources. Then run the first refresh.

Keep manifest details out of the main conversation unless the user requests them or needs exported records to resume later.
