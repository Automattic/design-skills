# Practice map

These IDs organize the design questions used in this skill. They retain the internal workflow's practice mapping. Refer to the [published practices](https://system.automattic.design/ai/design-best-practices-for-agentic-experiences/) for the broader design context. The summaries below are prompts for applying the practices to a feature; the team's concrete requirements come from its product context.

## Capturing intent

### P1 Clarify intent

For ambiguous requests, identify the choice the product needs the user to make. Check whether structured options, presets, or a scoped question can resolve it. Allow a user who already supplied enough detail to continue. Clarification should remain part of the task flow.

### P2 Know when to step back

Identify where a direct interaction, a human handoff, or an honest boundary is the better next step. Define what the user sees when generation is unavailable or inappropriate. Check that the fallback helps them continue toward their goal.

### P3 Facilitate corrections

Help people preserve useful work while changing an output. Establish which parts can be edited directly and which need regeneration. Carry intent and context forward. Identify when retrying or regenerating could replace manual edits and make recovery available where the product supports it.

### P4 Set expectations early

Make the entry point, supported tasks, and important limits understandable when the user needs them. Surface changes in scope or context during the interaction. Phrase constraints in terms of the user's task and give a next step when a boundary is reached.

## Showing the work

### P5 Make reasoning transparent

Identify the evidence, user inputs, and assumptions that matter to a recommendation. Put that context where the user judges the result. Support adjustments to relevant parameters. Explain the decision at an appropriate level without implying that the product exposes a model's private internal reasoning.

### P6 Plan for failures

Consider failed requests, inaccessible data, partial completion, low confidence, and interrupted operations. Each state needs an understandable outcome and a next step. Distinguish an operation that can be reversed from side effects that cannot, and base success messages on confirmed system results.

### P7 Preview actions

Match the interaction to impact, audience, and reversibility. For consequential changes, show the target, relevant parameters, and effects before execution. Let users correct the proposal. A low-risk draft or easily reversible change can use a lighter interaction consistent with the user's authorization.

## Trust and boundaries

### P8 Implement real limits

Identify constraints that need enforcement in permissions, APIs, schemas, components, or checks. Determine which results must be deterministic and how the implementation ensures them. Use the product's own design system and documented extension rules where those apply.

### P9 Disclose AI involvement

Consider where users encounter an AI interaction or generated output. Define an understandable account of AI involvement and how that information reaches downstream audiences when relevant. Scope statements to the actual generated or automated behavior. Record applicable policy or legal requirements only with their supporting source.

### P10 Communicate uncertainty

Show when a result depends on incomplete evidence or probabilistic interpretation. Distinguish an uncertain answer from a verified calculation. Make the uncertainty understandable and perceivable, including for assistive-technology users, and provide an actionable unknown or insufficient-data state.

### P11 Provide user control

Identify the controls for automation, remembered preferences, and the product's continuing model of the user. Make those controls reachable from the relevant flow. Allow users to correct preferences and change the level of assistance as their needs change.

### P12 Get consent in context

Clarify what data or action is covered by the user's authorization. Show material scope changes when they arise and obtain the needed choice in context. Present the relevant recipient, data, and consequences in plain language. Avoid adding repeated confirmation to actions already authorized in scope.

### P13 Maintain an audit trail

For actions performed on the user's behalf, provide a usable record of the confirmed result, timing, and relevant target. Make agent and user actions distinguishable. Define recovery or escalation paths where available, and distinguish an attempted action from a successful or partially completed one.
