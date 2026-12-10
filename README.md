# Design Skills

Reusable design skills maintained by Automattic. Each skill includes instructions in `SKILL.md` and the files needed to follow them.

| Skill | Purpose | Requirements |
| --- | --- | --- |
| [jtbd-copy](plugins/a8c-design/skills/jtbd-copy/SKILL.md) | Review and rewrite copy through a Jobs to Be Done lens | User-provided copy or a flow description |
| [design-mockups](plugins/a8c-design/skills/design-mockups/SKILL.md) | Explore HTML/CSS designs in a local gallery | File access, a terminal, Node.js 20+, npm, and a browser |
| [wordpress-mockups](plugins/a8c-design/skills/wordpress-mockups/SKILL.md) | Build WordPress UI mockups using bundled tokens, icons, and components | Ability to read the bundled files and create HTML |
| [design-tokens](plugins/a8c-design/skills/design-tokens/SKILL.md) | Create and validate design tokens, themes, and platform outputs | File access and Python 3 for validation; Node.js/npm for optional builds |
| [voiceover-scriptwriting](plugins/a8c-design/skills/voiceover-scriptwriting/SKILL.md) | Write, normalize, and time narration scripts | Python 3.10+ for bundled checks; provider access for optional audio generation |
| [wpds-changes](plugins/a8c-design/skills/wpds-changes/SKILL.md) | Summarize public WordPress design system activity | Web/GitHub search and access to the current date |
| [feedback-triage](plugins/a8c-design/skills/feedback-triage/SKILL.md) | Decide on feedback items and follow approved work | Python 3 and a browser for the interactive page |
| [agentic-design-brief](plugins/a8c-design/skills/agentic-design-brief/SKILL.md) | Apply agentic interaction practices through a brief, decisions check, and close-out | Feature context; designs, repository access, and file persistence are optional |
| [wp-librarian](plugins/a8c-design/skills/wp-librarian/SKILL.md) | Research the public history and reasoning behind WordPress and Gutenberg decisions | Web or repository research tools, or source excerpts supplied by the user |
| [define-primary-user](plugins/a8c-design/skills/define-primary-user/SKILL.md) | Define a primary segment and a behavioral recruitment filter | Product context and evidence supplied by the user |
| [agentic-ux-copy](plugins/a8c-design/skills/agentic-ux-copy/SKILL.md) | Write and review interface copy using supplied voice guidance | Copy or a surface description; Python 3 for the optional linter |
| [decision-gate-pack](plugins/a8c-design/skills/decision-gate-pack/SKILL.md) | Assemble an evidence-based continue, refine, or stop decision brief | Project context and available evidence; optional file access for saved records |
| [feedback-consolidator](plugins/a8c-design/skills/feedback-consolidator/SKILL.md) | Consolidate feedback into a rolling record of themes, decisions, and gaps | Supplied feedback or selected connected sources; scheduling and publishing are optional |
| [design-avatar](plugins/a8c-design/skills/design-avatar/SKILL.md) | Create a terminal ASCII avatar or a personalized name card | Name cards work in chat; image conversion needs Python 3.9+ and Pillow |

## Install

Use the instructions for your agent in the [plugin README](plugins/a8c-design/README.md). The skill folders use the [Agent Skills format](https://agentskills.io/specification). Each agent needs the capabilities listed above to complete the workflow.

For Claude Code, run these commands inside a session.

```text
/plugin marketplace add Automattic/design-skills
/plugin install a8c-design@design-skills
```

## Maintenance and contributions

Automattic maintains the source skills and any public replacements in its internal plugin repository. Maintainers prepare and review public exports before updating this repository. The internal export automation still needs to be configured.

To suggest an improvement or contribute a skill, [open an issue](https://github.com/Automattic/design-skills/issues) or follow [CONTRIBUTING.md](CONTRIBUTING.md). Maintainers bring accepted skill changes into the internal source and include them in a public export.

## License

[GPL-2.0-only](LICENSE)
