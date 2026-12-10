# Banned words, phrases, and patterns — UX writing edition

Statistically flagged AI-writing markers (sources: Wikipedia's "Signs of AI writing" / WP:LLM, and the Pew Research Center 2026 Common Crawl analysis of ~490,000 pages). Never use any of these in UI copy. Replace with something concrete or delete the sentence.

**Maintenance note:** model-era vocabulary shifts. Wikipedia tracks "delve" fading through 2024–25 while "emphasizing", "enhance", and "showcasing" rise in the GPT-5 era. This list needs an owner and a review cadence (proposed: quarterly, owned by whoever holds the Rules/Guardrails doc). `scripts/lint_slop.py` encodes this list — update both together. The linter grades entries that are only sometimes slop ("robust", "landscape", "navigate", "showcase") as CHECK rather than ERROR, so a legitimate literal use passes CI; everything else is an ERROR. It matches ordinary inflections too — "unlock" also catches "unlocks" and "unlocking".

**What the linter deliberately leaves to a reader:** words whose offence is entirely contextual ("experience" and "workflow" used as praise), the concrete-verbs-on-abstractions family (a bare "lands" or "hits" is usually innocent), and every structural pattern below. Regexes for those would flag more good copy than bad.

## Banned vocabulary

delve, tapestry, landscape (figurative), testament, vibrant, pivotal, crucial, intricate, meticulous, bolster, garner, underscore, interplay, multifaceted, nuanced (as filler), foster, leverage (as verb), utilize, commence, facilitate, encompass, paramount, groundbreaking, cutting-edge, game-changing, transformative, revolutionary, seamless(ly), robust (outside engineering), comprehensive (describing own output), endeavor, aforementioned, harness, spearhead, navigate (figurative), showcase, highlighting, emphasizing, enhancing, unprecedented, remarkable, stunning, profound, effortless(ly), holistic, synergy, myriad, plethora

## Banned UI-specific vocabulary

**Marketing puffery verbs** (the "landing page voice"): unlock, elevate, supercharge, streamline, empower, unleash, discover (as CTA), embark, dive in, level up, transform, boost (as generic verb), master (as verb)

**Abstract-experience nouns**: journey, ecosystem, experience (as in "a seamless experience"), workflow (as praise), magic, superpowers, "everything you need", "all in one place", "the power of"

**Concrete verbs on abstract concepts** (the @evilluendas family): lands, hits, bites, grabs, hooks (when the subject is an abstraction — "your dashboard lands here", "it bites into the data")

## Banned phrases

- "Manage your [X]"
- "Welcome to [X]" / "Welcome to your [X]"
- "Everything you need to [X], all in one place"
- "Take [your X] to the next level"
- "Your journey begins/starts here"
- "Not just X, but Y" / "It's not just about X — it's about Y"
- "It's worth noting that..." / "It's important to note that..."
- "In today's [adjective] [noun]..."
- "Whether you're a [X] or a [Y]..."
- "From X to Y" (range opener)
- "Let's dive in" / "Let's explore"
- "The best part:"
- "Here's the thing:"
- "At its core..."
- "At the end of the day..."
- "The bottom line is..."
- "Unlock the power of..."
- "Supercharge your..."
- "Elevate your..."
- "Streamline your..."
- "I hope this helps"
- "Great question!"

## Banned openers (agent chat artifacts)

"Certainly,", "Absolutely,", "Sure,", "You're absolutely right!", "I'd be happy to...", "As an AI...", "Moreover,", "Furthermore,", "Additionally,", "Interestingly,", "Notably,", "Importantly,", "Indeed,"

## Banned structural patterns

- **Negative parallelism** — "not X, it's Y" in any form
- **Rule of three** — defaulting to triads ("fast, flexible, and reliable") when the content doesn't genuinely have three items
- **Prompt-parroting description** — a description that restates the user's request or the heading it sits under
- **Synonym cycling** — the same idea repeated across cards with swapped vocabulary
- **Hedging stacks** — "could potentially", "may possibly"
- **Copula avoidance** — "serves as" / "stands as" instead of "is"
- **Three consecutive sentences of identical length**
- **Welcome-hero template** — heading + capability-list paragraph on every generated page

## Era-specific vocabulary (context, not rules)

- 2023–mid 2024 (GPT-4 era): delve, tapestry, testament, meticulous, pivotal, garner, interplay, underscore, vibrant
- Mid 2024–mid 2025 (GPT-4o era): align with, emphasizing, enhance, fostering, highlighting, showcasing, pivotal
- Mid 2025 onward (GPT-5 era): emphasizing, enhance, highlighting, showcasing

Model-specific first-word tells: ChatGPT opens "as/yes/sure/here/creating/certainly"; Claude opens "in/from/this/how/here"; Grok overuses "causal", "empirical", "correlate".
