# Changelog

All notable changes to the `a8c-design` plugin will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.3.0] - 2026-12-08

### Added

- `agentic-design-brief` — apply agentic interaction practices through a brief, decisions check, and close-out.
- Practice map, trade-off guide, examples index, and brief template for `agentic-design-brief`, with public references in place of internal sources.
- `wp-librarian` — research the public history and reasoning behind WordPress and Gutenberg decisions.
- Public source list, research steps, and summary structure for `wp-librarian`, covering GitHub, Trac, Make WordPress, and the WordPress documentation.
- `define-primary-user` with its segmentation, constraint, and recruitment framework.
- `agentic-ux-copy` with a blank voice template, writing references, examples, and Python linter.
- `decision-gate-pack` with its decision brief template and optional document and messaging integrations.
- `feedback-consolidator` with a supplied-feedback workflow, selected source adapters, retained evidence, and optional scheduling and publishing.

- `design-avatar` — create a terminal ASCII avatar or a personalized name card.
- Local Pillow-based image converter and name card instructions for `design-avatar`.

### Changed

- Adapt the four new workflows to supplied evidence, user project storage, and available agent capabilities.
- Keep research attribution as plain text in the UX copy guidelines and exclude completed brand profiles.
- Document the public skills and their requirements.

## [2.2.0] - 2026-11-18

### Added

- `feedback-triage`, which turns a call transcript, meeting notes, a thread or a review into a triage page where you mark every point Do it, Park or Skip, with notes. The agent then builds the approved items one branch at a time and reports each result back on its item. In Claude Code with claude.ai Artifacts, decisions and progress sync through the page's shared store. Elsewhere, the page runs as a local file and exports decisions to paste back into the chat.

## [2.1.0] - 2026-11-18

### Fixed

- Keep the voiceover research attribution as plain text and remove the reference to an unavailable companion skill.

### Added

- `design-tokens` with its token templates, reference guides, and Python validator.
- `voiceover-scriptwriting` with its reference guides and duration and normalization scripts.
- `wpds-changes` for summaries of public WordPress design system activity.

### Changed

- Document requirements and installation for all six public skills.
- Keep the existing public `jtbd-copy` name for the internal `product-jtbd-copy` workflow.

## [2.0.1] - 2026-11-18

### Fixed

- Match the `jtbd-copy` skill name to its directory and use the user's request as input across agents.
- Complete the mockup server setup and list nested mockups automatically.

### Changed

- Remove the `add-skill` workflow from the public plugin and route contributions through maintainers and the internal source.
- Document installation for Claude Code, Codex, ChatGPT, and other agents.
- Describe the collection's public scope and add packaging for individual skill downloads.
- Check skill names, metadata, manifests, and local Markdown links in pull requests.
- Prepare individual skill ZIPs on a draft GitHub release from a matching version tag.

## [2.0.0] - 2026-04-10

### Changed

- **Breaking:** renamed plugin from `design` to `a8c-design`. All slash commands are now `/a8c-design:<skill>` (e.g. `/a8c-design:add-skill`, `/a8c-design:jtbd-copy`, `/a8c-design:design-mockups`, `/a8c-design:wordpress-mockups`). Reinstall with `/plugin install a8c-design`.

## [1.1.0] - 2026-04-10

### Added

- `design-mockups` skill — rapidly prototype and present HTML/CSS design mockups with a local preview server, organized into style exploration, site templates, and section iteration phases (contributed by Shaun Andrews, ported from [shaunandrews/agent-skills](https://github.com/shaunandrews/agent-skills))
- `wordpress-mockups` skill — build accurate WordPress/Gutenberg UI mockups using pre-extracted design tokens, 321 icons, 12 components, and site editor patterns (contributed by Shaun Andrews, ported from [shaunandrews/agent-skills](https://github.com/shaunandrews/agent-skills))

## [1.0.0] - 2026-04-10

### Added

- `jtbd-copy` skill — rewrite any copy (product UI, landing pages, marketing, emails) through a Jobs to Be Done lens
- `add-skill` skill — guided contribution workflow for adding new skills to this plugin
