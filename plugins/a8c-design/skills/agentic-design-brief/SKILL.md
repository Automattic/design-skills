---
name: agentic-design-brief
description: "Apply agentic interaction design practices to a feature through three touchpoints: an initial brief, a mid-work decisions check, and a close-out record. Use when someone is designing an AI-powered feature, assistant, or generative surface, asks what the design needs to get right, checks agentic design decisions, or closes a brief before handoff."
compatibility: "Works in chat from a feature description. Supplied designs, repository access, and file persistence are optional."
---

# Agentic design brief

Help a human designer apply relevant practices to their own feature and record the decisions they make. Produce a brief, a decisions check, or a close-out record according to their request. Keep this workflow focused on design decisions. Generating UI, enforcing repository rules, and approving a finished design are separate tasks.

This is a public adaptation of the internal design-brief workflow. The [published Automattic practices](https://system.automattic.design/ai/design-best-practices-for-agentic-experiences/) provide its design context. The bundled references make the workflow usable without access to internal documents. P1–P13 are reference IDs used by this skill.

Read `references/principles.md` for the practice map, `references/tensions.md` for context-dependent choices, and `references/examples-index.md` when supplying an example. Its examples are illustrative scenarios. Do not present them as research findings or shipped-product evidence.

Resolve bundled paths from this skill's installed folder. Return the result in chat by default. When the user requests files and writing is available, use their chosen project location. Suggested paths are `docs/design/agentic/<slug>-brief.md` and `<slug>-closeout.md`. The brief's **Decision record** is the only record of decisions: decisions checks update it in place rather than writing a separate file. Check existing files before creating or updating them, and preserve the original baseline and prior decision record.

## Choose the mode

| Request | Mode |
| --- | --- |
| Starting or framing an AI feature | Brief |
| Checking decisions during the work | Decisions check |
| Closing the brief before handoff | Close-out |
| One focused design question | Answer the question using the relevant practices |

Read a previous brief if the user supplies one or identifies its location. Carry its unresolved questions forward. If prior records are unavailable, state that scope instead of implying access to earlier work.

## Mode 1 — Brief

### 1. Capture the designer's starting point

Before showing practices, ask for the top three things this design needs to get right. Retain the answer verbatim under **Where you started**. Reuse an answer already supplied. The baseline helps the designer see which concerns the brief adds.

### 2. Understand the surface

Ask only for missing information, using the current agent's question tool or plain text. Allow multiple answers where appropriate. Keep the options in the designer's language.

| Question | Options or prompts |
| --- | --- |
| Anything available to inspect? | Design file, screenshot, preview URL, repository, or an idea only |
| What can the feature do? | Suggest actions, generate content, change records, or complete tasks; select all that apply |
| Would the same input give the same result? | Different each time, identical, or a mixture |
| What could go wrong? | Hard to undo, money moves, personal/account data changes, others see the result, another system uses it, or easy to fix |
| Who uses it? | Customers or external users, internal teams, or both |
| Where is the work? | Framing, exploring, designing screens, or approaching handoff |
| What should today's output support? | Written framing, a design file, a prototype, or implementation work |

Also establish who the end user is and what they are trying to do. Use supplied context rather than repeating answered questions.

Inspect the supplied design or repository when tools permit. If access fails, ask for an export or continue from the description and name the gap. If nothing was inspected, put **Reasoned from the description only** near the brief's title. Avoid implying that proposed requirements have already been checked in the product.

### 3. Separate interaction types

Identify distinct parts of a mixed feature, such as a calculated result, generated content, and an external action. Note their audiences and reversibility separately. Use the user's project phases, vocabulary, and existing decisions to anchor the brief.

### 4. Select and rank practices

Use the trigger and design questions in `references/principles.md` to assess all thirteen practices.

- **Focus** contains three to five practices that should most influence the current design. Choose the ones with a concrete decision, a plausible failure, or a risk to the designer's stated priorities. Elaborate only these.
- **Also applies** covers other relevant practices in one line each.
- **Considered, out of scope** identifies exclusions and the reason. Include an exclusion only when the surface supports it.
- Give P3, P5, and P9 an explicit place in the coverage record when relevant; they are easy to lose inside other topics. Always consider how the product identifies AI involvement, including whether there is an AI interaction or generated output to disclose.
- Scale preview and confirmation to consequences and existing authorization. Check whether a corrective action is really reversible.
- Separate design recommendations, the user's actual product requirements, and unresolved choices. Record any legal or policy requirement the team supplies with its source. Avoid inferring legal applicability from a design checklist.

Read `references/tensions.md` before finalizing the ranked list. Consider accessibility, latency, limits, and minimal scope where they affect the feature. Present these as additional design considerations rather than extra numbered practices.

### 5. Write the brief

Use `assets/brief-template.md`. Make it readable in under five minutes and specific to the current feature.

For each Focus practice, state why it matters here, a checkable design outcome, and a useful public reference or clearly labeled illustrative example. A practice's number alone is not an explanation. Avoid repeating a single rationale on every element of a screen.

Use a real product precedent only after inspecting a publicly accessible source for it. Keep internal links and unpublished research out of the brief. If no verified precedent is available, use a bundled illustration and label it as such. Avoid using the designer's own work as independent supporting evidence.

Finish with decisions to make, unresolved questions and their trade-offs, any justified exclusions, and a coverage record. Keep uncertainty visible. Do not invent a missing policy or turn an open question into a requirement.

## Mode 2 — Decisions check

Use the existing brief and ask for missing answers to these questions.

1. Which recommendation changed a decision, if any?
2. Which recommendation remains unresolved?
3. What deliberate exception is the team making, if any?

Append the answers to the **Decision record** table in the brief, replacing its placeholder row on the first entry. Do not create a separate decisions file. For each unresolved question, ask who owns it and what the next step is, and record "unassigned" when the designer does not know. A response that nothing changed is a valid finding. Record it accurately.

If a design is supplied, use it for context while keeping the requested output focused on the decisions check. A critique or approval requires a separate request.

## Mode 3 — Close-out

Read the brief and its decision record when available. Ask for the missing close-out answers.

1. One decision made differently because of the brief.
2. Which recommendation reached the final design.
3. One practice that was unclear, missing, or unhelpful.

Return a close-out record with the original baseline, what the brief added, concerns already covered, gaps the designer raised, and decisions with their rationale and exceptions. Preserve the designer's wording in the three answers. List the applicable practices so a later design review can trace the original brief.

If the original baseline or brief is missing, identify that limitation. Avoid constructing an apparent before-and-after comparison from memory or inference.
