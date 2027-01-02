"""The simple splitter: a fixed number of words, ignoring structure.

It is the baseline the structure-aware splitter has to beat, so it keeps
everything, including page numbers and repeated page headers.
"""

from __future__ import annotations

from . import tokens
from .documents import Document, sections
from .models import Passage
from .settings import MAX_TOKENS, NAIVE_OVERLAP, NAIVE_WORDS


def split(document: Document) -> list[Passage]:
    """Windows of NAIVE_WORDS words, each repeating the last NAIVE_OVERLAP.

    A window ends early if it reaches the model's limit, which happens in tables:
    a number is several tokens.
    """
    words = [(n, w) for n, ln in enumerate(document.lines, 1) for w in ln.split()]
    labels = sections(document)
    passages = []
    start = 0
    while True:
        end = _window_end(words, start)
        passages.append(_passage(document, labels, words[start:end]))
        if end == len(words):
            return passages
        start = max(end - NAIVE_OVERLAP, start + 1)


def _window_end(words: list[tuple[int, str]], start: int) -> int:
    budget = MAX_TOKENS - tokens.SPECIAL_TOKENS
    end = start
    while end < min(start + NAIVE_WORDS, len(words)):
        budget -= tokens.count(words[end][1])
        if budget < 0:
            break
        end += 1
    return max(end, start + 1)


def _passage(
    document: Document, labels: list[str], words: list[tuple[int, str]]
) -> Passage:
    lines: dict[int, list[str]] = {}
    for number, word in words:
        lines.setdefault(number, []).append(word)
    first = words[0][0]
    return Passage(
        source=document.source,
        section=labels[first - 1],
        subheading="",
        heading="",
        text="\n".join(" ".join(w) for w in lines.values()),
        line_numbers=tuple(lines),
    )
