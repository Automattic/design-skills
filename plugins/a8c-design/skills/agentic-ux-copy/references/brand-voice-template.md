# Brand voice context — fill-in template

Resolve `references/` paths from the installed `agentic-ux-copy` skill folder. Store this completed profile in your project or supply it in the conversation.

Complete this once per brand or product and supply it to any agent generating user-facing copy — paste it into the session, reference it in a build agent's instructions, or save it as `docs/content/voice/{brand}.md` in your project. Ten minutes to fill in, and it matters more than any amount of prompt phrasing — Railsware's estimate is that persona and tone instructions do only around 5% of the work people assume they do. The examples carry the rest.

The two rules that make this work: (1) **examples, not adjectives** — real copy from your product teaches voice; "friendly and concise" teaches nothing; (2) **negative constraints** — anything you don't forbid, the model defaults to.

**Where the source doesn't cover a section, say so in the section itself** — and say what the agent should do instead. A section reading "Not covered by the source. Until this is filled in, don't write performance or compliance claims, and flag any such copy for review" is doing real work. A blank section reads as "nothing to say here", and a section filled with plausible-sounding material you invented is worse than either.

---

# {Brand or product name} — brand voice context

## 0. Source and provenance

Fill this in whenever the file was distilled from an existing guide, so a reader can get back to the original.

* **Distilled from:** (title and where it lives)
* **Date distilled:**
* **Supersedes:** (any older doc this replaces)
* **Deliberately not captured:** (strategy, pricing, competitive intel, channel plans — whatever lives in the source but has no slot here)
* **Refresh by:** re-distilling from the source, not hand-patching this file

## 1. Audience (be specific)

Not "B2B marketers" — "mid-level marketing managers at enterprise SaaS companies with 500–5,000 employees, who spend most of their day in dashboards."

**Who uses this product:**

**Segments.** If the brand serves distinct audiences whose vocabulary differs, list them separately — a developer and a first-time creator do not get the same sentence. Name which segment a given piece of copy is for, and what shifts between them.

| Segment | Who they are | What the copy emphasises | Vocabulary shift |
|---|---|---|---|
| (e.g. developers) | | | |
| (e.g. creators) | | | |

Some brands deliberately keep **one register for every reader**. If so, say that here rather than inventing differences — it's a real instruction, not a missing answer.

**Who the copy is about.** Separate from who's reading. A brand can address everyone identically and still be strict about what it calls the people being referred to, and this is where copy most often goes wrong.

| Person being referred to | Term |
|---|---|
| The person reading the UI | (e.g. **you** — never "the user") |
| Someone who has bought | (e.g. **customer**) |
| Someone who hasn't bought yet | (e.g. **shopper**) |
| Traffic in metrics or analytics | (e.g. **visitor**, and only there) |

## 2. Voice in three to five adjectives

Pick words a designer would defend in review. (Good: "dry, plain-spoken, warm, precise". Weak: "professional, friendly, modern".)

**Adjectives:**

## 3. Anti-examples — what this brand is NOT

Three to five things the output must never resemble. These are load-bearing: silence equals defaults.

**Anti-examples:** (e.g. "corporate SaaS hero copy", "Stripe-lookalike", "no exclamation-mark energy", "never says 'unlock' or 'supercharge'")

## 4. Real copy examples (10–15, across element types)

Paste actual copy from the product — headings, buttons, empty states, error messages, card descriptions. Label each with its element type. This section is the single highest-leverage part of the document.

**Headings:**

* (example)
* (example)

**Buttons / CTAs:**

* (example)
* (example)

**Empty states:**

* (example)
* (example)

**Error messages:**

* (example)
* (example)

**Descriptions / body:**

* (example)
* (example)

## 5. Hard constraints

* **Reading level:** plain adult language, ~8th grade (default; adjust only with reason)
* **Length caps:** (e.g. headings ≤ 5 words, buttons ≤ 3 words, descriptions ≤ 2 sentences)
* **Casing:** (e.g. sentence case everywhere, including buttons)
* **Terminal punctuation in headings:** (e.g. no full stops at the end of headlines)
* **Tooltip and helper-text length:** (default: one or two sentences, never at the cost of a needed caveat — technical products usually need the longer end)
* **Contractions:** (default: yes, always)
* **Exclamation marks:** (default: none)
* **Emoji:** (default: none in UI copy)

## 5a. Claims: what may and may not be said

The highest-risk section. Copy the approved wording **verbatim** — an agent must never paraphrase a claim into a new one, round a figure, or upgrade a track record into a guarantee.

| Approved claim (exact wording) | Forbidden version | Why |
|---|---|---|
| (e.g. "Since 2005, we've delivered more than 99.99% uptime") | (e.g. "Guaranteed 99.999% uptime") | (e.g. we do not guarantee uptime) |

* **Numbers that may be cited:** (with their source)
* **Capabilities that must not be claimed:**
* **Where to check before publishing:**

## 6. Banned patterns

Reference the full list in `references/banned-words-ux.md`, plus any brand-specific additions:

* No prompt-parroting ("Manage your X", capability-list heroes)
* No repeated titles or shared sentence shapes within a view
* No concrete verbs on abstract concepts ("lands", "hits", "bites")
* No negative parallelism ("not just X, it's Y")
* No marketing puffery ("unlock", "elevate", "supercharge", "streamline", "seamless", "effortless")
* **Brand-specific bans:** (add your own — e.g. "no 'delightful'", "never say 'simply'")

## 6a. Product names and domain vocabulary (linter allowlist)

Words this product uses legitimately that would otherwise trip the banlist — product and feature names, and domain terms the subject matter actually requires. "Enhanced Conversions" is a product, not puffery; "journeys" can be the thing being measured.

List them here, one per line, and keep the same list in a `.lint-slop-allow` file next to the copy so CI agrees with the agent:

```
(e.g. Enhanced Conversions)
(e.g. Discover)
(e.g. journeys)
```

Allowlist the term rather than deleting the rule — the rule still protects every other use.

**Naming a competitor.** If this brand writes head-to-head comparisons, the rules go here. A good default set: ground every claim in the competitor's own pricing page or docs; prefer a specific number to a vague adjective; state the real trade-off rather than only the downside; never misrepresent by omission; vary phrasing between comparisons; flag anything unverified for review instead of rounding it up.

## 7. Aesthetic constraints (optional — for layout-generating agents)

Fill in only what's true; leave blank only if you want the agent to ask.

* **Type:** (exact font names, weights)
* **Colour:** (named tokens with hex values; explicit negatives — "no blues or purples", "no white backgrounds")
* **Spacing/radius:** (pixel rules)
* **References:** (2–3 sites or screens whose voice/design this product resembles)
* **Personality adjectives (visual):** 3–5, plus 3–5 visual anti-examples

## 8. Maintenance

Refresh this document with new best-of copy as the product evolves — a stale snapshot calcifies last year's voice. Cadence: (monthly / quarterly / per release).
