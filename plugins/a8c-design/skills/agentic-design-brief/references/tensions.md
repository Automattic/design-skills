# Choices and gaps to discuss

Use these questions when the surface makes them relevant. They describe design trade-offs rather than settled rules for every product.

## Edit or regenerate

A generated image, layout, and calculated report have different correction mechanisms. Check what the underlying system can preserve. Choose a useful correction path and retain context and versions where possible. Avoid assuming that edit-in-place is always better than another generation.

## Preview or act with recovery

Consider reversibility, audience, side effects, existing authorization, and whether the user can assess the result before seeing it applied. A draft can be a useful preview. A live update with an irreversible side effect needs a different interaction. Explain which consequences can actually be undone.

## Audit detail

Choose the detail the user needs to understand and recover from an action. Define meaningful success, failure, and partial completion records. Keep sensitive content out of unnecessary log fields. Ask the team about its retention and access rules rather than inventing them.

## Design-system fit

Check the product's actual components, tokens, accessibility expectations, and extension process. Use a configured system where the project has one. A component library alone does not establish that the generated composition is accessible or correct.

## Accessibility

Include keyboard use, focus management, screen-reader announcements, perceivable status, interruption controls, and recovery. Streaming output, waiting states, and generated layouts need explicit consideration. Use the [WCAG quick reference](https://www.w3.org/WAI/WCAG22/quickref/) to identify relevant accessibility criteria. A brief is not a conformance assessment.

## Latency and continuity

Distinguish working from stalled states. Decide whether the user can leave, cancel, or resume. Make progress and completion meaningful. State performance targets as proposed targets or supplied measurements, rather than inventing a response-time guarantee.

## Usage limits and cost

If the feature has quotas or charges, establish when the user learns about them and what happens at a limit. Use the product's actual commercial rules. Label an unknown as a question for the team.

## Minimal scope and implementation constraints

Use the simplest interaction that satisfies the stated task. Avoid adding modes, analytics, controls, or decoration without a user or product need. Where a preview exists, it must not perform the external action it depicts. Where an action reports completion, the implementation needs evidence of the result.

## Product decisions remain product decisions

A principle can identify a useful question without resolving it. Record the team's choice, why it fits this surface, and any deliberate exception. Keep general design guidance distinguishable from the team's policy, its verified evidence, and its unresolved questions.
