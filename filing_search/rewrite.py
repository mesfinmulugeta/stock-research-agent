"""Adds the filing's own words to a question, without an LLM.

A question in plain words can miss a passage that says the same in filing
language. Two sources of terms, both only ever added to the question:

- abbreviations each company defines in its own filings, such as "MCBU";
- glossary.toml, a short list of general finance terms.
"""

from __future__ import annotations

import re
import tomllib
from collections import Counter
from functools import cache
from pathlib import Path

from . import documents

GLOSSARY = Path(__file__).parent / "glossary.toml"

_LINKING = set("a an and as at by for from in of on or our the to with".split())
_SHORT = r"[A-Z][A-Za-z&]{1,7}"
_DEFINITIONS = (
    # Mobile and Client Business Unit (“MCBU”)
    re.compile(rf"(?P<long>(?:[\w’'&/-]+ ){{1,10}})\((?:the )?[“\"](?P<short>{_SHORT})[”\"]"),
    # original equipment manufacturers, or OEMs
    re.compile(rf"(?P<long>(?:[\w’'&/-]+ ){{1,9}}[\w’'&/-]+), or (?P<short>{_SHORT})\b"),
    # CECL: Current expected credit loss
    re.compile(rf"^(?P<short>{_SHORT}): (?P<long>.{{5,90}})$"),
)
_COMMON = 3
"""A word in this many of a company's names, such as "business" and "unit", says
little about which one is meant, so a question needn't have it."""


def rewrite(question: str, ticker: str) -> str:
    """The question, followed by any filing terms that go with it."""
    added = [*_abbreviations_for(question, ticker), *_glossary_terms_for(question)]
    return f"{question} ({'; '.join(added)})" if added else question


def _words(text: str) -> list[str]:
    """Lower case, without possessives and plurals."""
    words = re.findall(r"[a-z0-9&]+", re.sub(r"[’']s?\b", "", text.lower()))
    return [w[:-1] if len(w) > 3 and w.endswith("s") and w[-2] != "s" else w for w in words]


def _contains(words: list[str], phrase: list[str]) -> bool:
    size = len(phrase)
    return any(words[i : i + size] == phrase for i in range(len(words) - size + 1))


# --- Abbreviations -----------------------------------------------------------


@cache
def abbreviations(ticker: str) -> dict[str, str]:
    """Each abbreviation a company defines in its filings, and its long name."""
    found: dict[str, Counter[str]] = {}
    for document in documents.load(ticker):
        for line in document.lines:
            for pattern in _DEFINITIONS:
                for match in pattern.finditer(line):
                    short = match["short"]
                    short = short.removesuffix("s") if short[-2:-1].isupper() else short
                    if long := _long_name(short, match["long"]):
                        found.setdefault(short, Counter())[long] += 1
    return {short: names.most_common(1)[0][0] for short, names in sorted(found.items())}


def _long_name(short: str, text: str) -> str:
    """The last words of `text` whose first letters spell `short`, or ""."""
    letters = [c for c in short.upper() if c.isalpha()]
    if len(letters) < 2:
        return ""
    words = text.split()
    parts = [(i, p) for i, w in enumerate(words) for p in re.split(r"[-/]", w) if p]
    start = None
    for i, part in reversed(parts):
        # "Office" starts the OCC's name, not the "of" after it.
        linking = part.lower() in _LINKING
        if part[0].upper() == letters[-1] and not (linking and len(letters) == 1):
            letters.pop()
            start = i
        elif not linking:
            return ""
        if not letters:
            return " ".join(words[start:])
    return ""


def _abbreviations_for(question: str, ticker: str) -> list[str]:
    names = abbreviations(ticker)
    asked = _words(question)
    content = {
        short: [w for w in _words(long) if w not in _LINKING] for short, long in names.items()
    }
    used = Counter(w for words in content.values() for w in set(words))
    added = []
    for short, long in names.items():
        if re.search(rf"\b{re.escape(short)}s?\b", question):
            if not _contains(asked, _words(long)):
                added.append(long)
            continue
        telling = [w for w in content[short] if used[w] < _COMMON]
        if len(telling) >= 2 and all(w in asked for w in telling):
            added.append(short)
    return added


# --- Glossary ----------------------------------------------------------------


@cache
def glossary() -> dict[str, list[list[str]]]:
    """Filing term to the plain phrases that stand for it, as lists of words."""
    sections = tomllib.loads(GLOSSARY.read_text(encoding="utf-8"))
    return {
        term: [_words(phrase) for phrase in phrases]
        for section in sections.values()
        for term, phrases in section.items()
    }


def _glossary_terms_for(question: str) -> list[str]:
    asked = _words(question)
    return [
        term
        for term, phrases in glossary().items()
        if any(_contains(asked, p) for p in phrases)
        and not all(_contains(asked, _words(t)) for t in term.split(";"))
    ]
