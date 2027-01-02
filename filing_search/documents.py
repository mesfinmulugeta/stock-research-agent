"""Loads the saved filings and finds their sections.

Only the .txt and .json files in data/filings/ are read, never the SEC or the
raw HTML, so results can be repeated from the repo alone.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .models import Source
from .settings import FILINGS, ROOT


@dataclass(frozen=True)
class Document:
    """One saved filing."""

    source: Source
    lines: tuple[str, ...]
    """Line 1 of the file is lines[0]. Many are blank."""


def load(ticker: str) -> list[Document]:
    """A company's saved filings, oldest period first."""
    folder = FILINGS / ticker
    metadata = {p: json.loads(p.read_text()) for p in sorted(folder.glob("*.json"))}
    [annual] = [m for m in metadata.values() if m["form"] == "10-K"]
    year_end = date.fromisoformat(annual["period_end"])
    documents = [
        Document(_source(path, m, year_end), _lines(path.with_suffix(".txt")))
        for path, m in metadata.items()
    ]
    return sorted(documents, key=lambda d: (d.source.period_end, d.source.filed))


def tickers() -> list[str]:
    return sorted(p.name for p in FILINGS.iterdir() if p.is_dir())


def _lines(path: Path) -> tuple[str, ...]:
    # Not splitlines(): it also breaks at characters other tools don't count.
    return tuple(path.read_text(encoding="utf-8").split("\n"))


def _source(path: Path, metadata: dict, year_end: date) -> Source:
    period_end = date.fromisoformat(metadata["period_end"])
    # A period up to a year (or 53 weeks) after the 10-K's is the next fiscal year.
    years_later = math.ceil((period_end - year_end).days / 371)
    return Source(
        ticker=metadata["ticker"],
        form=metadata["form"],
        fiscal_year=year_end.year + years_later,
        period_end=period_end,
        filed=date.fromisoformat(metadata["filed"]),
        accession=metadata["accession"],
        file=str(path.with_suffix(".txt").relative_to(ROOT)),
    )


# --- Sections ----------------------------------------------------------------

COVER = "Cover and contents"
RELEASE = "Earnings release"

_PART = re.compile(r"part (i{1,3}|iv)\b", re.I)
_ITEM = re.compile(r"item (\d{1,2}[abc]?)\. (?=\w|\[)", re.I)
_ITEMS = {
    "10-K": set("1 1A 1B 1C 2 3 4 5 6 7 7A 8 9 9A 9B 9C 10 11 12 13 14 15 16".split()),
    "10-Q": set("1 1A 2 3 4 5 6".split()),
}
_AUDIT_REPORT = "Report of Independent Registered Public Accounting Firm"
_EXHIBITS = re.compile(r"(exhibit index|index to exhibits)$", re.I)
_POINTER_LINES = 5


def sections(document: Document) -> list[str]:
    """The section each line belongs to, one entry per line."""
    if document.source.form not in _ITEMS:
        return [RELEASE] * len(document.lines)
    known = _ITEMS[document.source.form]
    part, current = "", COVER
    result = []
    for line in document.lines:
        if match := _PART.match(line):
            part = match[1].upper()
        # In a table of contents an Item is a table row ("Item 1. | ...") or has
        # its title on the next line ("Item 1."). The real heading has neither.
        # Item numbers a form doesn't have are cross-references in the text.
        elif " | " not in line and (match := _ITEM.match(line)):
            if (item := match[1].upper()) in known:
                in_part = f"Part {part} " if document.source.form == "10-Q" else ""
                current = f"{in_part}Item {item}"
        result.append(current)
    return _label_statements(document, result)


def _label_statements(document: Document, labels: list[str]) -> list[str]:
    """Mark the financial statements that a 10-K keeps under Item 15.

    NVDA's Item 8 only points there. Without this label, its income statement
    would look like part of the exhibit list.
    """
    lines = document.lines
    item_8 = [i for i, s in enumerate(labels) if s == "Item 8" and lines[i]]
    if not item_8 or len(item_8) > _POINTER_LINES:
        return labels
    item_15 = [i for i, s in enumerate(labels) if s == "Item 15"]
    start = next(i for i in item_15 if lines[i] == _AUDIT_REPORT)
    end = next(i for i in item_15 if i > start and _EXHIBITS.match(lines[i]))
    return [
        "Item 15 Financial Statements" if start <= i < end else label
        for i, label in enumerate(labels)
    ]
