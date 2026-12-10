# Agentic UX Copy Kit — Guidelines

*How to use the `agentic-ux-copy` skill to get interface copy that reads as written-for-your-product rather than generated — from any agent.*

---

## What this kit is

When an agent designs or generates a surface for you — a site, a block, a layout, a theme — the words inside the output are written by a model: page titles, section headings, card descriptions, empty states, button labels, error copy. When that copy carries the fingerprints of AI-generated writing, the whole surface reads as machine-made, no matter how sound the interaction design is. Designers inherit it and rewrite by hand.

The tells are measurable, not anecdotal. Pew Research Center classified roughly 490,000 English-language webpages from Common Crawl (January 2021 to July 2026) and found AI-typical vocabulary ("delve", "interplay", "testament") has more than doubled since 2023, while negative parallelism ("it's not just X, it's Y") has nearly tripled. By the 2026 samples, about 9.4% of .com pages showed signs of AI authorship — roughly double the rate for .org. Post-hoc detection stays unreliable, so the fix has to come at generation time: constrain the agent while it writes, not after.

This kit works like the voiceover kit: a brand-agnostic core in the skill, per-brand context files loaded on demand, and a deterministic linter. **Guaranteed minimum:** even with no brand context at all, the skill produces copy that avoids the documented tells and flags the gaps it filled.

**What's in the box:**

```
agentic-ux-copy/
├── SKILL.md                       ← the agent reads this first; rules + intake
├── references/
│   ├── GUIDELINES.md              ← this guide (human-facing; the agent doesn't need it)
│   ├── banned-words-ux.md         ← the full banlist (the standard; the linter enforces it)
│   ├── brand-voice-template.md    ← fill in once per brand
│   └── example-output.md          ← before/after calibration for a settings screen
└── scripts/
    └── lint_slop.py               ← deterministic banned-pattern checker (CI-ready)
```

---

Completed voice profiles are user-created project files. Use `docs/content/voice/{brand}.md` or your chosen location. If your agent cannot write files, keep the profile as text and supply it with future requests.

## Quick start: three paths

### Path A — "Just generate the copy"

Point any agent at `SKILL.md` and describe the surface. If no brand context exists, the agent asks four questions in one message (audience, voice adjectives + anti-examples, real copy samples, hard constraints), then generates — filling any gap with the most conservative choice and flagging it. It self-checks against the banlist and runs the linter before presenting.

### Path B — "Make it sound like our brand"

**If you already have a messaging guide, style guide, or voice-and-tone doc, start there.** Hand it to the agent — pasted, attached, or as a path — and it distils the guide into a compact brand file, records what it came from, and asks you only about what the guide didn't cover. Save it as `docs/content/voice/{brand}.md`.

Why distil rather than point the agent at the guide itself? Long documents get partially read, and you can't tell which half was applied. The brand file is a short, refreshable cache of the guide — not a replacement for it, and not a fork: it names its source and the date it was distilled, so you re-distil when the source changes rather than maintaining two documents.

**With no existing guide:** fill in `references/brand-voice-template.md` once per product (about ten minutes), or have the agent run the onboarding interview for you. From then on, either way: "Generate the empty states for checkout, in the {brand} voice."

The two rules that make the template work: **examples, not adjectives** — real copy from your product teaches voice; "friendly and concise" teaches nothing. And **negative constraints** — anything you don't forbid, the model defaults to. The highest-leverage section is the 10–15 real copy examples labelled by element type.

Two sections earn their keep when a brand gets real: **segments**, because a developer and a first-time creator don't get the same sentence, and **claims**, which holds approved wording verbatim beside the version that must never ship ("Since 2005, we've delivered more than 99.99% uptime" / never "guaranteed 99.999%"). Claims are where a wrong agent output stops being a style problem.

### Path C — "Enforce it in CI"

This is the safety net for copy written *without* the skill. "CI" (continuous integration) just means your repo runs checks automatically on every change — no person, no agent. The linter is built for this: it prints a report and exits with a failure code when must-fix findings remain, so the repo can reject the change.

```bash
python3 agentic-ux-copy/scripts/lint_slop.py copy.md   # prints findings; exit 1 = must fix
```

Setting it up is a one-time task for whoever maintains the repo — most CI systems can run it with a couple of lines. Don't start here, though: prove the skill works in normal agent use first, then add the net. (For heavier prose linting — style guides, consistency rules — graduate to [Vale](https://vale.sh) with custom rules; the banlist maps one-to-one onto its rule types.)

---

## The variables: what the agent will ask you

| Variable | Why it matters | Default if you say "you decide" |
|---|---|---|
| Audience | Drives vocabulary and reading level | Asks; won't guess |
| Voice adjectives + anti-examples | The calibration target | Conservative neutral + flagged gap |
| Real copy examples | Examples teach voice; adjectives barely move it | Generates uncalibrated, flagged |
| Hard constraints (caps, casing, emoji, exclamation) | Prevents default drift | Skill defaults (contractions yes, exclamation/emoji no) |
| Brand file | Everything above, codified | Offers onboarding |

---

## The rules, in plain language

**The three hard bans.** No *parroting* — the user just asked for this; a description must add information or not exist. No *repetition* — unique within the view, varying in sentence structure, not just synonyms. No *concrete verbs on abstract concepts* — "your dashboard lands here" is the most obviously machine-written sentence in existence.

**Per-element discipline.** Headings name the thing plainly. Buttons name the action ("Save changes", never "Submit" or "Elevate"). Empty states offer the next action, never a philosophy. Errors name the constraint and one next step. Body copy is the exception, not the default — most screens need less copy than the model wants to write.

**The tone floor.** Plain adult language, roughly 8th-grade reading level — but never childish. This is Jakob Nielsen's finding: ChatGPT tested at 16th-grade readability, comprehensible to the top 5–10% of readers, and asking it for 8th grade produced 10th-grade text — he had to request 6th to get 8th. Push it down too hard and the tone turns juvenile for adults ("That's a big deal!"), so the target is plain *and* mature.

**Honesty.** Never invent statistics, benchmarks, or capabilities. Unsupported specifics get removed, not rewritten.

---

## Running the linter

**Short version: the agent does this automatically.** When the skill generates or reviews copy, it runs the linter itself — you'll see it as an ordinary shell command in the agent's transcript, followed by the agent fixing whatever it found:

```
$ python3 scripts/lint_slop.py checkout-copy.md
line    2  ERROR  [prompt-parroting: 'manage your'] — the user just asked for this — say something new
line    5  ERROR  [negative-parallelism: "it's not just"] — state what the thing IS
line    5  CHECK  [seamless] — banned as praise; check the claim

3 finding(s), 2 must-fix.
```

…with the agent rewriting the flagged lines before handing anything over. You never need to open a terminal for the skill to work.

The commands are for when *you* want to check something independently — say, copy another agent generated:

```bash
python3 agentic-ux-copy/scripts/lint_slop.py copy.md          # a file of copy
cat generated.txt | python3 agentic-ux-copy/scripts/lint_slop.py -   # stdin
```

- **ERROR** = a documented AI tell; must fix (banned vocabulary, puffery, prompt-parroting phrases, chatbot openers, negative parallelism, hedging stacks, invented timing, implied roadmap).
- **CHECK** = verify in context (words that are legitimate sometimes — "robust" in engineering copy, "navigate" in a nav metaphor, exclamation marks and emoji if the brand allows).
- Each finding names the line and the exact text that tripped it, so two hits in the same category are still told apart.
- Exit 1 = ERROR findings remain, so it gates CI.

**Product names and domain words.** A real product will have words that trip the banlist legitimately — a feature called Enhanced Conversions, a Discover tab, "journeys" as the thing being measured. Allowlist them rather than losing the rule:

```bash
python3 scripts/lint_slop.py copy.md --allow "Enhanced Conversions,Discover,journeys"
```

The linter looks for `.lint-slop-allow` beside the copy first, then in the working directory. With stdin it uses the working directory. Use one term per line and `#` for comments. An explicit `--allow-file` overrides automatic lookup. Record the same list in the brand file, section 6a.

Code is skipped, so a stylesheet's `!important` is not read as an exclamation mark, and fenced code blocks are ignored wholesale.

The linter catches vocabulary and pattern regexes. **Structural judgments — parroting, repeated titles, synonym cycling, rule-of-three — stay with the agent's self-check or a human reviewer**, which is why the linter complements the skill rather than replacing it.

---

## Maintenance

- **The banlist eras.** Model vocabulary shifts: Wikipedia tracks "delve" fading through 2024–25 while "emphasizing", "enhance", "showcasing" rise. The banlist and the linter need an owner and a quarterly review — update `references/banned-words-ux.md` and `scripts/lint_slop.py` together.
- **Brand files are living documents.** Refresh with new best-of copy as the product evolves — a stale snapshot calcifies last year's voice. Monthly/quarterly/per release.
- **Test the skill** when you change it: generate copy for a real surface with and without the skill, and compare against `references/example-output.md`.

---

## Where this came from

Built from the design writing team's research into AI-slop prevention: Wikipedia's "Signs of AI writing" (WP:LLM), the Pew Research Center 2026 Common Crawl analysis, Jakob Nielsen's readability tests, NN/g's study of product-embedded genAI and its State of UX 2026 report, and practitioner guidance on voice-and-tone snapshots (Kaleigh Moore) and example-heavy context (Railsware). Companion kit: the **voiceover-scriptwriting** kit for spoken-word and TTS work — same architecture, different medium.
