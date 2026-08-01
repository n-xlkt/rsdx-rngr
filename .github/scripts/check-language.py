#!/usr/bin/env python3
"""Check Markdown prose against ASD-STE100 and the rules in CONTRIBUTING.md.

ASD-STE100 Issue 9 holds 53 rules and a dictionary of about 900 approved words.
The dictionary needs a license, so this script does not hold it. It checks the
mechanical rules only:

- sentence length: 20 words for a procedure, 25 for a description
- paragraph length: 6 sentences
- active voice
- simple verb forms, with no compound tense
- "-ing" forms only as an approved technical noun
- a deny-list of words outside the approved vocabulary
- a deny-list of past-tense narrative, which belongs in CHANGELOG.md

The standard also caps a noun cluster at 3 words. That rule needs a
part-of-speech tagger, so this script does not check it.

Usage:  check-language.py [path ...]
"""

from __future__ import annotations

import re
import sys
from bisect import bisect_right
from pathlib import Path

MAX_WORDS_PROCEDURE = 20
MAX_WORDS_DESCRIPTION = 25
MAX_SENTENCES_PER_PARAGRAPH = 6


def words(text: str) -> set[str]:
    """Return a set from a space-separated list."""
    return set(text.split())


# Past-tense narrative. A repository states what it is, never what it was.
NARRATIVE = {
    r"\bonce (held|failed|was|had|used)\b": "state the rule, not the incident",
    r"\bused to\b": "state the rule, not the incident",
    r"\bpreviously\b": "delete",
    r"\boriginally\b": "delete",
    r"\bno longer\b": "state what is true",
    r"\bhad been\b": "state what is true",
    r"\bwhile it was\b": "state what is true",
    r"\bthis is not theoretical\b": "delete",
    r"\bturned out\b": "delete",
    r"\bwe (found|added|chose|decided|made)\b": "state the rule",
    r"\bM[0-9]\b": "a milestone belongs in the plan, not the repository",
}

# Words outside the approved vocabulary, and their approved replacement.
DENY = {
    "unrepresentable": "not possible",
    "provenance": "source",
    "palindrome": "symmetrical",
    "degeneracy": "collapse",
    "narrativization": "text",
    "canonical": "primary",
    "normative": "primary",
    "idiomatic": "usual",
    "parametric": "calculated",
    "perceptually": "to the eye",
    "monotonic": "always decreasing",
    "indirection": "an extra layer",
    "theoretical": "not real",
    "surfaced": "showed",
    "straddle": "cross",
    "utilize": "use",
    "leverage": "use",
    "facilitate": "help",
}

# American English. ASD-STE100 permits either, but one project uses one form.
BRITISH = {
    "colour": "color",
    "behaviour": "behavior",
    "organis": "organiz",
    "licence": "license",
    "centre": "center",
    "analyse": "analyze",
    "normalis": "normaliz",
    "serialis": "serializ",
    "capitalis": "capitaliz",
    "recognis": "recogniz",
    "initialis": "initializ",
    "summaris": "summariz",
    "minimis": "minimiz",
    "maximis": "maximiz",
    "prioritis": "prioritiz",
}

# These end in -ed but act as an adjective or a noun, not a past participle.
NOT_PARTICIPLE = r"(?!red\b|unchecked\b|need\b|speed\b|seed\b|feed\b|embed\b)"

PASSIVE = re.compile(
    r"\b(is|are|was|were|be|been|being)\s+" + NOT_PARTICIPLE + r"(\w+ed|written"
    r"|shown|held|built|given|known|taken|seen|made|kept|drawn|set)\b",
    re.IGNORECASE,
)

# The passive form reads better than the active form in these fixed phrases.
PASSIVE_ALLOWED = re.compile(
    r"\b(is|are)\s+(generated|enforced|tracked|derived|installed|dropped|"
    r"pinned|banned|required|reported|recorded|removed)\b",
    re.IGNORECASE,
)

# The standard permits the infinitive, the imperative, and the simple tenses.
COMPOUND_TENSE = re.compile(
    r"\b(have|has|had|will have|would have|could have|should have)\s+"
    r"(been|\w+ed|done|gone|seen|taken|made|written|shown|given|known)\b",
    re.IGNORECASE,
)

# An "-ing" form is a verb form unless it names a thing.
GERUND_VERB = re.compile(
    r"\b(is|are|was|were|be|been|being|by|for|after|before|while|when|start|"
    r"stop|begin|avoid|prevent|risk)\s+(\w{4,}ing)\b",
    re.IGNORECASE,
)
GERUND_ALLOWED = words("""
    string thing during setting warning heading wrapping encoding spacing
    missing existing matching following remaining logging nothing everything
    breaking pending leading trailing
""")

IMPERATIVE_START = re.compile(
    r"^(add|run|use|write|delete|keep|set|give|merge|never|do|make|put|read|"
    r"check|install|generate|report|list|pick|prefer|assert|state|link|mark|"
    r"parameterize|consolidate|change|regenerate|call|open|start|stop|avoid)\b",
    re.IGNORECASE,
)

SKIP_LINE = ("|", "#", ">", "-", "*", "<!--")


def paragraphs(text: str) -> list[tuple[int, list[str]]]:
    """Return prose paragraphs as (first line number, lines)."""
    out: list[tuple[int, list[str]]] = []
    current: list[str] = []
    start = 0
    fenced = False
    for number, line in enumerate(text.split("\n"), start=1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        skip = (
            fenced
            or not line.strip()
            or line.lstrip().startswith(SKIP_LINE)
            or re.match(r"^\s*\d+\.\s", line)
        )
        if skip:
            if current:
                out.append((start, current))
                current = []
            continue
        if not current:
            start = number
        current.append(line)
    if current:
        out.append((start, current))
    return out


def split_sentences(lines: list[str]) -> list[str]:
    """Return the sentences in a paragraph, with markup removed."""
    joined = " ".join(lines)
    joined = re.sub(r"`[^`]*`", "code", joined)
    joined = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", joined)
    parts = re.split(r"(?<=[.:!?])\s+", joined)
    return [p.strip() for p in parts if p.strip()]


def check_sentence(sentence: str) -> list[str]:
    """Return the rule breaks in one sentence."""
    found: list[str] = []
    procedure = bool(IMPERATIVE_START.match(sentence))
    limit = MAX_WORDS_PROCEDURE if procedure else MAX_WORDS_DESCRIPTION
    count = len(sentence.split())
    if count > limit:
        kind = "procedure" if procedure else "description"
        found.append(f"{count} words in a {kind}, limit {limit}")

    passive = PASSIVE.search(sentence)
    if passive and not PASSIVE_ALLOWED.search(sentence):
        found.append(f"passive voice '{passive.group(0)}'")

    compound = COMPOUND_TENSE.search(sentence)
    if compound:
        found.append(f"compound tense '{compound.group(0)}' — use the simple tense")

    found.extend(
        f"'-ing' verb form '{m.group(0)}'"
        for m in GERUND_VERB.finditer(sentence)
        if m.group(2).lower() not in GERUND_ALLOWED
    )
    return found


def check_patterns(text: str, path: Path) -> list[str]:
    """Return the narrative and vocabulary breaks in a whole file.

    One alternation for each group, so the text is scanned twice rather than
    once for every term. Line numbers come from a prebuilt newline index.
    """
    newlines = [i for i, ch in enumerate(text) if ch == "\n"]

    def line_of(offset: int) -> int:
        return bisect_right(newlines, offset) + 1

    found: list[str] = []
    for pattern, advice in NARRATIVE.items():
        found.extend(
            f"{path}:{line_of(m.start())}: narrative '{m.group(0)}' — {advice}"
            for m in re.finditer(pattern, text, re.IGNORECASE)
        )

    replacements = {**DENY, **BRITISH}
    combined = re.compile(
        r"\b(" + "|".join(sorted(replacements, key=len, reverse=True)) + r")\w*\b",
        re.IGNORECASE,
    )
    found.extend(
        f"{path}:{line_of(m.start())}: '{m.group(0)}' is not approved — "
        f"use '{replacements[m.group(1).lower()]}'"
        for m in combined.finditer(text)
    )
    return found


def check(path: Path) -> list[str]:
    """Return every rule break in one file."""
    text = path.read_text(encoding="utf-8")
    problems: list[str] = []

    for start, lines in paragraphs(text):
        sentences = split_sentences(lines)
        if len(sentences) > MAX_SENTENCES_PER_PARAGRAPH:
            problems.append(
                f"{path}:{start}: {len(sentences)} sentences in one paragraph, "
                f"limit {MAX_SENTENCES_PER_PARAGRAPH}"
            )
        for sentence in sentences:
            problems.extend(f"{path}:{start}: {p}" for p in check_sentence(sentence))

    problems.extend(check_patterns(text, path))
    return problems


def main(argv: list[str]) -> int:
    """Check every path given, or every Markdown file below the directory."""
    targets = [Path(a) for a in argv[1:]] or sorted(Path().rglob("*.md"))
    skip = (".venv", "node_modules", "CHANGELOG.md")
    problems: list[str] = []
    for path in targets:
        if path.is_symlink() or any(s in str(path) for s in skip):
            continue
        problems.extend(check(path))

    for problem in problems:
        print(problem)
    print(f"\n{len(problems)} language problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
