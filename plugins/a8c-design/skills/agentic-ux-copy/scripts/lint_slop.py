#!/usr/bin/env python3
"""lint_slop.py — deterministic checker for AI-slop patterns in UI copy.

Encodes references/banned-words-ux.md: banned vocabulary, marketing puffery,
banned phrases and openers, negative parallelism, hedging stacks, and the
other tells that mark copy as machine-written. Keep the reference file and
this script in sync — the reference is the standard; this is the enforcement.

Usage:
    python3 lint_slop.py copy.md
    cat component-copy.txt | python3 lint_slop.py -

Levels:
    ERROR  — must fix before shipping (clear AI tell)
    CHECK  — verify in context (word can be legitimate; judgment call)

Banned words are matched with their ordinary inflections ("unlock" also catches
"unlocks", "unlocked", "unlocking"), and every finding names the exact text that
tripped it.

Exit code 0 if clean (CHECKs allowed), 1 if any ERROR findings — suitable
for CI. Structural judgments (parroting, repetition, rule-of-three,
sentence-length uniformity) are not detectable by regex and stay with the
reviewer or the agent's self-check.
"""

import argparse
import re
import sys
from pathlib import Path

# Single words that are always slop in UI copy. (word, hint)
BANNED_WORDS = {
    "delve": "write the specific thing it does",
    "tapestry": "delete the metaphor",
    "testament": "state the fact instead",
    "vibrant": "name what is actually colourful/lively",
    "pivotal": "say why it matters, or cut",
    "crucial": "say why it matters, or cut",
    "intricate": "be specific about the detail",
    "meticulous": "show the care; don't claim it",
    "bolster": "use a plain verb (strengthen, add)",
    "garner": "use a plain verb (get, earn)",
    "underscore": "use a plain verb (show, confirm)",
    "interplay": "describe the relationship",
    "multifaceted": "name the facets or cut",
    "foster": "use a plain verb (build, encourage)",
    "utilize": "use 'use'",
    "commence": "use 'start'",
    "facilitate": "name what actually happens",
    "encompass": "use 'include'",
    "paramount": "say why, or cut",
    "groundbreaking": "show what's new instead",
    "cutting-edge": "show what's new instead",
    "game-changing": "show the change instead",
    "transformative": "show the change instead",
    "revolutionary": "show the change instead",
    "seamlessly": "describe the actual flow",
    "effortless": "describe the actual flow",
    "effortlessly": "describe the actual flow",
    "holistic": "name the parts",
    "synergy": "describe the combined effect",
    "myriad": "give a number or 'many'",
    "plethora": "give a number or 'many'",
    "endeavor": "use a plain noun",
    "aforementioned": "repeat the noun",
    "spearhead": "use a plain verb (lead)",
    "harness": "use a plain verb (use, connect)",
    "unprecedented": "state the actual first",
    "remarkable": "state what's notable",
    "stunning": "state what's striking",
    "profound": "state the depth in facts",
    # puffery verbs
    "unlock": "name the action the user takes",
    "elevate": "name the improvement",
    "supercharge": "name the improvement",
    "streamline": "name what gets simpler",
    "empower": "name the capability",
    "unleash": "name the capability",
    "embark": "name the first step",
    "transform": "name the change",
}

# Words legitimate in some contexts — flag for human/agent judgment. (word, note)
CHECK_WORDS = {
    "landscape": "banned when figurative; fine for literal landscapes",
    "robust": "banned as praise; fine in engineering contexts",
    "nuanced": "banned as filler; fine when nuance is the point",
    "leverage": "banned as a verb; fine as a finance noun",
    "navigate": "banned figuratively; fine for literal navigation UI",
    "showcase": "banned as a verb; fine as a product noun if it is one",
    "comprehensive": "banned describing your own output",
    "seamless": "banned as praise; check the claim",
    "journey": "abstract-experience noun; usually cut",
    "ecosystem": "abstract-experience noun; usually cut",
    "magic": "abstract-experience noun; usually cut",
    "superpowers": "abstract-experience noun; usually cut",
    "discover": "weak as a CTA; fine in literal contexts",
    "boost": "generic praise verb; name the effect",
    "master": "weak as a verb ('master your settings')",
    "highlighting": "GPT-5-era tell; fine for a literal highlight feature",
    "emphasizing": "GPT-5-era tell; name what changes",
    "enhance": "GPT-5-era tell; name the improvement",
    "dive": "'dive in' is a banned opener",
}

# Multi-word phrases and regex patterns that are always slop. (name, regex, hint).
# Matched case-insensitively against the original line, so casing here is free.
BANNED_PATTERNS = [
    # "Manage your X" is a heading/description tell, so anchor it to the start of a
    # sentence. Mid-sentence ("...manage your code where you already work") is fine.
    ("prompt-parroting", r"(?:^|(?<=[.!?]\s))manage your\b", "the user just asked for this — say something new"),
    ("welcome-hero", r"\bwelcome to\b", "capability-list heroes are the worst offender"),
    ("capability-hero", r"\beverything you need\b", "add information or don't exist"),
    ("puffery", r"\bto the next level\b", "name the improvement"),
    ("puffery", r"\blevel up\b", "name the improvement"),
    ("puffery", r"\bunlock the power of\b", "name the capability"),
    ("puffery", r"\bsupercharge your\b", "name the improvement"),
    ("puffery", r"\belevate your\b", "name the improvement"),
    ("puffery", r"\bstreamline your\b", "name what gets simpler"),
    ("abstract-noun", r"\bjourney (?:begins|starts)\b", "empty states offer next actions, not philosophy"),
    ("abstract-noun", r"\bthe power of\b", "show the mechanism"),
    ("negative-parallelism", r"\bnot just\b[^.!?\n]*\bbut\b", "state what the thing IS"),
    ("negative-parallelism", r"\bnot only\b[^.!?\n]*\bbut\b", "state what the thing IS"),
    ("negative-parallelism", r"\bit'?s not (?:just|only|about)\b", "state what the thing IS"),
    ("filler", r"\b(?:it'?s|that'?s) worth noting\b", "if it's worth noting, note it plainly"),
    ("filler", r"\bimportant to note\b", "if it's important, just say it"),
    ("filler", r"\bin today'?s\b", "delete the time-setting throat-clear"),
    ("filler", r"\bwhether you'?re a\b", "be direct to the reader you have"),
    ("filler", r"\blet'?s dive in\b", "no announcer energy"),
    ("filler", r"\blet'?s explore\b", "no announcer energy"),
    ("filler", r"\bthe best part:\b", "lead with the point"),
    ("filler", r"\bhere'?s the thing:\b", "lead with the point"),
    ("filler", r"\bat its core\b", "delete"),
    ("filler", r"\bat the end of the day\b", "delete"),
    ("filler", r"\bthe bottom line is\b", "just say the bottom line"),
    ("chatbot-artifact", r"\bi hope this helps\b", "never appear in shipped copy"),
    ("chatbot-artifact", r"\bgreat question\b", "never appear in shipped copy"),
    ("chatbot-artifact", r"\bi'?d be happy to\b", "never appear in shipped copy"),
    ("chatbot-artifact", r"\bas an AI\b", "never appear in shipped copy"),
    ("chatbot-artifact", r"\byou'?re absolutely right\b", "never appear in shipped copy"),
    ("hedge-stack", r"\bcould potentially\b", "pick one or commit"),
    ("hedge-stack", r"\bmay possibly\b", "pick one or commit"),
    ("hedge-stack", r"\b(?:may|might|should) be able to\b", "say whether it does or doesn't"),
    ("copula-avoidance", r"\b(?:serves|stands) as\b", "prefer 'is'"),
    # "all in one place" was caught, bare "in one place" was not — the heading form.
    ("capability-hero", r"\bin one place\b", "add information or don't exist"),
    # Timing and roadmap the interface cannot actually promise.
    ("invented-timing", r"\bwithin the (?:hour|next \w+)\b", "don't promise timing the product can't guarantee"),
    ("invented-timing", r"\b(?:shortly|momentarily)\b", "say what happens, or give a real interval"),
    ("implied-roadmap", r"\bcoming soon\b", "don't ship a roadmap promise in the UI"),
    ("implied-roadmap", r"\bin the coming (?:days|weeks|months)\b", "don't ship a roadmap promise in the UI"),
    ("implied-roadmap", r"\b(?:will be available|launching) soon\b", "don't ship a roadmap promise in the UI"),
]

# Opener words flagged only at the start of a line of copy.
OPENER_RE = re.compile(
    r"^(?:certainly|absolutely|sure(?=[!,.:])|moreover|furthermore|"
    r"additionally|interestingly|notably|importantly|indeed)\b[!,.:]?\s+",
    re.IGNORECASE,
)

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002700-\U000027BF\U0001F600-\U0001F64F\U00002600-\U000026FF]"
)


def word_pattern(word: str) -> re.Pattern:
    """Match a banned word and its ordinary inflections.

    "unlock" also catches "unlocks"/"unlocked"/"unlocking"; "elevate" also catches
    "elevates"/"elevated"/"elevating". Hyphenated entries ("game-changing") are
    matched as written.
    """
    stem = re.escape(word[:-1]) if word.endswith("e") and "-" not in word else re.escape(word)
    suffix = r"(?:e|es|ed|ing)" if stem != re.escape(word) else r"(?:s|es|ed|ing)?"
    return re.compile(rf"\b{stem}{suffix}\b")


WORD_RES = {w: word_pattern(w) for w in list(BANNED_WORDS) + list(CHECK_WORDS)}


# Lines that are code, not copy. A stylesheet's "!important" is not an exclamation
# mark, and a selector is not a sentence. Fenced blocks are skipped wholesale.
CODE_FENCE_RE = re.compile(r"^\s*(?:```|~~~)")
CODE_LINE_RES = [
    re.compile(r"!important"),
    re.compile(r"^\s*(?://|/\*|\*/|<!--)"),
    re.compile(r"^\s*(?:import|from|const|let|var|function|class|def|return|export)\b"),
    re.compile(r"^\s*[.#]?[\w-]+(?:\s*,\s*[.#]?[\w-]+)*\s*\{"),   # CSS selector
    re.compile(r"^\s*[-\w]+\s*:\s*[^\s].*;\s*$"),                  # CSS declaration
    re.compile(r"^\s*[{}\[\]();]+\s*$"),
    re.compile(r"^\s*</?[a-zA-Z][\w-]*(?:\s[^>]*)?/?>\s*$"),         # a bare HTML tag
]


HASH_COMMENT_RE = re.compile(r"^\s*#\s")
COPY_PREFIX_RE = re.compile(r'''^\s*(?:(?:>|#{1,6}(?=\s)|[-+*](?=\s)|\d+[.)](?=\s)|[*_"'“‘])\s*)*''')


def is_code(line: str, markdown: bool) -> bool:
    if not markdown and HASH_COMMENT_RE.match(line):
        return True
    return any(r.search(line) for r in CODE_LINE_RES)


def load_allowlist(paths, inline):
    """Terms this product legitimately uses: product names, domain vocabulary.

    "Enhanced Conversions" is a product, not puffery; "journeys" can be the
    subject matter. Allowed terms are masked before matching, so they can't
    trip a rule, and nothing else on the line is affected.
    """
    terms = []
    for raw in inline:
        terms += [t.strip() for t in raw.split(",")]
    for path in paths:
        try:
            with open(path, encoding="utf-8") as f:
                terms += [ln.strip() for ln in f
                          if ln.strip() and not ln.lstrip().startswith("#")]
        except OSError as exc:
            print(f"error: cannot read allowlist {path}: {exc}", file=sys.stderr)
            raise SystemExit(1)
    terms = [t for t in terms if t]
    if not terms:
        return None
    terms.sort(key=len, reverse=True)
    return re.compile("|".join(re.escape(t) for t in terms), re.IGNORECASE)


def mask(line: str, allow_re):
    """Blank out allowed terms, preserving length so columns still line up."""
    if allow_re is None:
        return line
    return allow_re.sub(lambda m: " " * len(m.group(0)), line)


def lint(text: str, allow_re=None, *, markdown=True):
    findings = []
    in_fence = False
    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.rstrip()
        if CODE_FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence or not line.strip() or is_code(line, markdown):
            continue
        copy = COPY_PREFIX_RE.sub("", line)
        norm = mask(re.sub(r"\s+", " ", copy), allow_re)

        lowered = norm.lower()
        for word, hint in BANNED_WORDS.items():
            m = WORD_RES[word].search(lowered)
            if m:
                findings.append((lineno, "ERROR", m.group(0), hint))
        for word, note in CHECK_WORDS.items():
            m = WORD_RES[word].search(lowered)
            if m:
                findings.append((lineno, "CHECK", m.group(0), note))
        for name, pattern, hint in BANNED_PATTERNS:
            m = re.search(pattern, norm, re.IGNORECASE)
            if m:
                findings.append((lineno, "ERROR", f"{name}: {m.group(0)!r}", hint))
        if OPENER_RE.match(norm):
            opener = OPENER_RE.match(norm).group(0).strip().rstrip(",").strip()
            findings.append((lineno, "ERROR", f"opener: {opener!r}", "agent chat artifact — delete"))
        if "!" in norm:
            findings.append((lineno, "CHECK", "exclamation mark", "default is none — confirm the brand allows it"))
        if EMOJI_RE.search(norm):
            findings.append((lineno, "CHECK", "emoji", "default is none in UI copy — confirm"))
        # Em dashes are a documented AI tell in bulk, but legitimate singly.
        # Ration them: more than one in a line of UI copy is the tell.
        if norm.count("\u2014") > 1:
            findings.append((lineno, "CHECK", "em dashes",
                             f"{norm.count(chr(0x2014))} in one line — ration them; "
                             "a period or a comma usually does the job"))
    return findings


DEFAULT_ALLOW_FILE = ".lint-slop-allow"


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Deterministic checker for AI-slop patterns in UI copy.",
        epilog="Allowlist a product name or domain term rather than deleting a rule: "
               "--allow 'Enhanced Conversions,Discover', or one term per line in "
               f"{DEFAULT_ALLOW_FILE} (picked up automatically).",
    )
    ap.add_argument("file", nargs="?", default="-",
                    help="copy file, or '-' for stdin (default)")
    ap.add_argument("--allow", action="append", default=[], metavar="TERMS",
                    help="comma-separated terms this product legitimately uses")
    ap.add_argument("--allow-file", action="append", default=[], metavar="PATH",
                    help=f"file of allowed terms, one per line (default: {DEFAULT_ALLOW_FILE})")
    args = ap.parse_args()

    allow_files = list(args.allow_file)
    copy_path = None if args.file == "-" else Path(args.file)
    if not allow_files:
        local_allow_file = Path.cwd() / DEFAULT_ALLOW_FILE
        if copy_path is not None and (copy_path.parent / DEFAULT_ALLOW_FILE).is_file():
            allow_files = [copy_path.parent / DEFAULT_ALLOW_FILE]
        elif local_allow_file.is_file():
            allow_files = [local_allow_file]
    allow_re = load_allowlist(allow_files, args.allow)

    try:
        text = sys.stdin.read() if args.file == "-" \
            else open(args.file, encoding="utf-8").read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 1

    markdown = copy_path is None or copy_path.suffix.lower() in {".md", ".markdown", ".mdown", ".mkd"}
    findings = lint(text, allow_re, markdown=markdown)
    if not findings:
        print("CLEAN — no banned vocabulary, phrases, openers, or pattern tells found.")
        return 0

    errors = 0
    for lineno, level, label, hint in findings:
        if level == "ERROR":
            errors += 1
        print(f"line {lineno:>4}  {level:<5}  [{label}] — {hint}")
    print(f"\n{len(findings)} finding(s), {errors} must-fix.")
    print("Replace with something concrete or delete the sentence. Structural checks")
    print("(parroting, repetition, rule-of-three) are not regex-detectable — self-check those.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
