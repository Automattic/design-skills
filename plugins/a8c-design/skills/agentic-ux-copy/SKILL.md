---
name: agentic-ux-copy
description: Generates UI copy (headings, descriptions, buttons, empty states, errors, labels) that reads as written-for-this-product rather than AI-generated. Enforces no prompt-parroting, no repeated titles, no model-vocabulary tells, plain-language reading level, and brand voice from supplied context. Use when generating, reviewing, or editing any user-facing copy inside a designed surface, screen, layout, block, or theme — especially when building agentic output for a designer to review.
---

# Agentic UX Copy

Produce interface copy that a designer would accept as their own. Every rule below exists because its violation is a documented, measurable AI tell — not because of taste.

Resolve `references/` and `scripts/` from this skill's installed folder. Save user-created voice profiles in the user's project at `docs/content/voice/{brand}.md` or a location they choose. Create the parent folder when saving. If file writing is unavailable, return the profile in chat for the user to keep. The banlist and lint script are bundled resources.

## Step 0 — Intake: ask before writing

Establish what the screen can do before drafting. If the design or supplied context leaves this unclear, ask which actions are available, what happens after each action, and what constraints affect the copy.

**Load the brand context** (audience, voice examples, anti-examples, hard constraints) if one was supplied — in the conversation, at `docs/content/voice/{brand}.md`, or at any path the user gives. Every copy decision must trace to it.

**If none was supplied, ask for what already exists before asking the four questions below.** Most teams have a messaging guide, style guide, or voice-and-tone doc already. Ingesting one beats interviewing: see **Step 0.5**.

**If none exists either, ask once, in a single message:**
1. What product/surface is this copy for, and who uses it — specifically, not "B2B marketers"?
2. Three to five voice adjectives a designer would defend in review? What does this brand *never* sound like?
3. Two or three lines of real copy from the product that sound right?
4. Any hard constraints — length caps, casing, emoji, exclamation marks, banned words?

Then offer to run the full onboarding and save the answers to `docs/content/voice/{brand}.md` using `references/brand-voice-template.md` (it also captures anti-examples, a copy-example library, and banned patterns — the parts that do the most work).

If the user declines onboarding, make the most conservative choice consistent with what you learned — never your trained default — and flag the gap. Silence equals defaults: every unconstrained decision reverts to the model's trained average.

## Step 0.5 — Bring your own guidelines (preferred over interviewing)

When the user has an existing messaging guide, style guide, brand book, or voice-and-tone doc — pasted, attached, or at a path — **distil it rather than asking them to retype it.**

Do not simply point the agent at the long document and work from it each turn. Long guides get partially read, and nobody can tell which half was applied. Produce a compact derived file instead:

1. **Read the whole source.** Never distil from a section you skimmed.
2. **Map it onto `references/brand-voice-template.md`.** Most guides fill the high-value sections quickly: voice principles → adjectives; any "language to avoid" list → banned patterns; sanctioned example copy, swipe copy, or approved lines → the copy-example library, labelled by element type.
3. **Copy approved wording verbatim.** Claim language especially — if the guide says "more than 99.99% uptime since 2005" and forbids "guaranteed 99.999%", both strings go in exactly as written. Never paraphrase a claim into a new one.
4. **Record provenance** in the file's header: the source's title, where it lives, the date you distilled it, and anything it supersedes. The brand file is a cache, not a fork — a reader must be able to go back to the original.
5. **Mark what the source does not cover** as an explicit gap rather than filling it. Then ask the user only about those gaps, in one message.
6. **Save to `docs/content/voice/{brand}.md`** and tell the user what you captured, what you left out and why, and which gaps still need them.

A guide written for humans will carry material this template has no slot for — strategy, competitive positioning, pricing, channel plans. Leave it out and say so. The brand file earns its keep by being short enough to load every turn.

**Refreshing:** when the source guide changes, re-distil rather than hand-patching, and update the date.

**Calibrate against `references/example-output.md`** — the same settings screen written twice, generated slop beside shipped-quality copy. Read it before drafting if you have not seen it this session.

**Load the banlist** from `references/banned-words-ux.md`. Never use any word, phrase, opener, or pattern on it. If you reach for one, replace it with something concrete or delete the sentence.

## The three hard bans

**No parroting.** Never restate the user's prompt, the feature's name, or the heading a description sits under. The user just asked for this; they know. A description must add information the user doesn't already have, or not exist. Worst offenders to refuse outright: "Manage your X" / "Welcome to Y — everything you need to Z in one place" capability-list heroes.

**No repetition.** Copy must be unique within the view and vary in *sentence structure*, not just vocabulary. Two cards with different purposes must not share a sentence shape. Synonym cycling ("manage" → "handle" → "oversee" across cards) is still repetition.

**No concrete verbs on abstract concepts.** "Your dashboard *lands* here." "It *bites* into the data." "The report *hits* your inbox." If the verb implies physical motion and the noun is an abstraction, pick another verb.

## Per-element rules

- **Headings** name the thing, plainly. If a description under a heading restates the heading, delete the description.
- **Buttons** name the action in the user's vocabulary: "Save changes", not "Submit". Never "Unlock", "Get started with", "Elevate".
- **Empty states** say what normally appears here, then the next step. "No products yet. Add your first product." — never "Your journey begins here."
- **Errors** name the specific constraint and one next step. Never a generic "Something went wrong."
- **Labels/tooltips** only appear when the field genuinely needs them, and never restate the label. Keep them as short as the meaning allows — one or two sentences at most. Don't cut a necessary caveat to hit a word count: on technical products the caveat *is* the value. Brevity serves clarity, never the other way round.
- **Body copy** is the exception, not the default. Most screens need less copy than you want to write.

## Structure rules

- **No negative parallelism.** "It's not just X — it's Y." "Not X, but Y." Banned entirely. State what the thing *is*.
- **No rule of three.** Don't default to triads ("fast, flexible, and reliable"). If the content genuinely has three items, fine; never because it sounds good.
- **No significance inflation.** Ordinary UI features are not "seamless", "effortless", "powerful", or "game-changing". Show the mechanism, let the user judge.
- **No hedging stacks.** "Could potentially", "may possibly" — pick one or commit.
- **Hedge only when genuinely uncertain.** "May", "might", "should", "about" are for real uncertainty, not politeness. If the system knows, say it: "Your payout arrives Tuesday", not "Your payout should arrive around Tuesday".
- **No invented timing or implied roadmap.** Never promise an interval the product can't guarantee ("within the hour", "shortly"), and never ship a roadmap in the UI ("coming soon"). If you don't know when, say what happens instead of when.
- **Ration em dashes.** One in a line is punctuation; several is a tell. A period or a comma usually does the job.
- **Don't narrate the screen.** Copy that describes what the user can already see adds nothing. If the table is visibly empty, don't caption it "No results found" *and* "There is nothing to show here" — say what to do next.
- **Vary sentence length.** No three consecutive sentences of the same length.
- **Contractions always.** "Don't", not "do not". UI copy that doesn't contract reads like documentation.

## Tone floor

Plain, adult, ~8th-grade reading level — but never childish. Short sentences, concrete nouns, active voice. Aim 8th grade; do not swing below it into "That's a big deal!".

## Voice calibration

If a brand context was supplied: match its *examples*, not its adjectives. Ask: what would this brand never say? What does its real copy look like — length, casing, humour, contractions? Your output should be indistinguishable from the samples.

Default if no context: direct, specific, contractions, no exclamation marks, no exclamation-mark energy. Trust the reader.

## Honesty

- Never invent statistics, benchmarks, or quotes. No real number → say "roughly" or omit.
- Never claim a capability the surface doesn't have.
- Unsupported specifics get removed, not rewritten.
- **Never paraphrase a sanctioned claim.** If the brand file gives approved wording, reproduce it exactly — don't round a figure, and don't turn a track record into a guarantee.
- **Naming a competitor:** ground every claim in their own pricing page or docs; prefer a specific number to a vague adjective; state the real trade-off rather than only the downside; never misrepresent by omission. Flag anything unverified for review instead of rounding it up.

## Lint before presenting

Run `python3 <skill-folder>/scripts/lint_slop.py <copy-file>` (or pipe text with `-`) on the final copy. Replace `<skill-folder>` with the installed skill location. Fix every ERROR finding; review CHECK findings. Exit code 1 means must-fix findings remain. The linter catches vocabulary, phrases, openers, and pattern regexes — structural judgments (parroting, repetition, rule-of-three) stay yours.

If you cannot execute files (e.g. a web assistant with no filesystem), apply the banlist rules manually during the self-check and say that the script check was skipped — never claim a lint ran that didn't.

## Self-check before presenting output

1. Any banlist word or phrase? → replace or delete.
2. Does any description restate its heading or the user's prompt? → delete or rewrite with new information.
3. Any repeated title or shared sentence shape across the view? → rewrite for structural variety.
4. Any concrete verb on an abstract concept? → replace.
5. Any negative parallelism, forced triad, or significance inflation? → rewrite plainly.
6. Three consecutive same-length sentences? → vary.
7. Would a designer who's seen a thousand AI drafts believe a human wrote this? If no → rewrite until yes.

Apply all rules silently. Never mention them. Never say "per the guidelines." Just write within them.
