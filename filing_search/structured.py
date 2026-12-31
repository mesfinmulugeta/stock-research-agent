"""The structure-aware splitter: cuts at Items, subheadings and paragraphs, and
keeps a table's rows with the title, units and periods that explain them.

The .txt files have no markup, so headings and tables are recognized from their
shape. The rules are guesses that hold for these filings; a wrong guess makes an
odd cut or label, never lost text.

A *block* is a group of lines with no blank line between them. The older 10-K
text spreads some table rows over several lines, and they stay in one block.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass, field

from . import tokens
from .documents import COVER, Document, sections
from .models import Passage, Source
from .settings import MAX_TOKENS

Line = tuple[int, str]

MAX_REPEATED_TOKENS = 150
"""Room for a long table's title, units and periods on each of its parts."""

MIN_PAGES = 10
"""How far numbers must count up, one by one, to be taken for page numbers."""

# --- Recognizing lines -------------------------------------------------------

_FURNITURE = re.compile(
    r"""table\ of\ contents
    | \(continued\)
    | _+
    | (\d+\ \|\ )?capital\ one\ financial\ corporation(\ \(cof\))?(\ \|\ \d+)?
    | \d+\ \|\ 20\d\d\ 10-[kq]
    | apple\ inc\.\ \|\ .*form\ 10-k\ \|\ \d+
    | nvidia\ corporation\ and\ subsidiaries
    | notes\ to\ (the\ )?(condensed\ )?consolidated\ financial\ statements
      (\ \((continued|unaudited)\))*
    """,
    re.I | re.X,
)
_PAGE_NUMBER = re.compile(r"\d{1,3}")
_DATA = re.compile(r"[$(]*[\d,]*\.?\d+[)%]*(bps|x)?|[—–-]|N/A|\*\*", re.I)
_STARTS_HEADING = re.compile(r"[a-z]?[^\W\d_a-z]")
"""A capital, after a small letter in names such as iPhone."""
_VALUE = re.compile(r"\(?\$?[\d,]*\.?\d+\)?%?|[—–-]")
_YEAR = re.compile(r"(19|20)\d\d")
_UNITS_OR_PERIOD = re.compile(
    r"""\(.*\)$
    | .*\b(months|year|years|quarter|weeks)\ ended\b
    | as\ of\b | for\ the\b
    | (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\ \d
    | (19|20)\d\d\b | change$ | amount$ | total$ | average$
    """,
    re.I | re.X,
)
_NOTE = re.compile(r"note \d+\s*[-–—.:]", re.I)
_AUDIT_REPORT = re.compile(r"report of independent registered", re.I)
_TABLE_INTRO = re.compile(r":$|\b(following|below)\b.*\btable|\btable\b.*\b(below|\d)", re.I)


def _is_sentence(text: str) -> bool:
    return text.startswith("•") or len(text.split()) > 15 or text.endswith((".", ";"))


def _is_heading(text: str) -> bool:
    return bool(
        _STARTS_HEADING.match(text)
        and not text.endswith((":", ","))
        and not _is_sentence(text)
        and not _UNITS_OR_PERIOD.match(text)
    )


@dataclass(frozen=True)
class _Block:
    lines: tuple[Line, ...]
    section: str

    @property
    def text(self) -> str:
        return " ".join(text for _, text in self.lines)

    @property
    def is_row(self) -> bool:
        texts = [text for _, text in self.lines]
        # A row with one value has no " | ": its value is on the next line.
        return any(" | " in t for t in texts) or (
            len(texts) > 1 and bool(_VALUE.fullmatch(texts[-1]))
        )

    @property
    def is_short(self) -> bool:
        """A heading, a unit, a period or a group label, but not a paragraph."""
        return not self.is_row and not _is_sentence(self.text)

    @property
    def title(self) -> str:
        """The heading this block holds, or "" if it isn't one."""
        texts = [text for _, text in self.lines]
        if len(texts) > 1 and texts[1].startswith("("):  # "Revenue:", "(In millions)"
            texts = [texts[0].removesuffix(":"), *texts[2:]]
        # Several short lines in one block are the column headings of a table.
        if self.is_row or len(texts) > 1 or not _is_heading(texts[0]):
            return ""
        return texts[0]

    @property
    def has_data(self) -> bool:
        """A row with values, as opposed to column headings."""
        cells = [c.strip() for _, t in self.lines for c in t.split(" | ")]
        return any(_DATA.fullmatch(c) and not _YEAR.fullmatch(c) for c in cells)


def _blocks(document: Document) -> list[_Block]:
    """The filing's blocks, without page numbers and repeated page headers."""
    labels = sections(document)
    lines = [(n, text) for n, text in enumerate(document.lines, 1)]
    dropped = {n for n, text in lines if _FURNITURE.fullmatch(text)}
    dropped |= _page_numbers(lines)
    filled = [(n, text) for n, text in lines if text]
    for (n, text), (after, following) in zip(filled, filled[1:]):
        # A number right before a page header is a page number, and "(Unaudited)"
        # right after one is part of it.
        if after in dropped and _PAGE_NUMBER.fullmatch(text):
            dropped.add(n)
        if n in dropped and following == "(Unaudited)":
            dropped.add(after)
    blocks: list[_Block] = []
    group: list[Line] = []
    for n, text in [*lines, (0, "")]:
        if text and n not in dropped:
            group.append((n, text))
        elif group:
            blocks.append(_Block(tuple(group), labels[group[0][0] - 1]))
            group = []
    return blocks


def _page_numbers(lines: list[Line]) -> set[int]:
    """Numbers on a line of their own that count up through the filing.

    NVDA's 10-Qs have no page header to recognize them by.
    """
    alone = [
        (n, int(text))
        for (_, above), (n, text), (_, below) in zip(lines, lines[1:], lines[2:])
        if _PAGE_NUMBER.fullmatch(text) and not above and not below
    ]
    runs: dict[int, list[int]] = {}
    for n, value in alone:
        runs[value] = [*runs.get(value - 1, []), n]
    longest = max(runs.values(), key=len, default=[])
    if len(longest) < MIN_PAGES or longest[0] not in runs.get(1, []) + runs.get(2, []):
        return set()  # Such as the page references in a list of tables.
    return set(longest)


# --- Grouping blocks ---------------------------------------------------------


@dataclass
class _Unit:
    """Blocks that belong together: one table, or the text under one heading."""

    section: str
    subheading: str
    blocks: list[_Block] = field(default_factory=list)
    header: list[Line] = field(default_factory=list)
    """For a table: its title, units and column headings, to repeat on each part
    if it has to be split."""


def _units(blocks: list[_Block]) -> Iterator[_Unit]:
    """Group blocks into tables and runs of text, keeping track of headings."""
    section = note = subheading = ""
    listed = _listed_notes(blocks)
    i = 0
    while i < len(blocks):
        if blocks[i].section != section:
            section, note, subheading = blocks[i].section, "", ""
        # No unit may cross into the next Item.
        end = next(
            (j for j in range(i, len(blocks)) if blocks[j].section != section),
            len(blocks),
        )
        if section == COVER:  # A list of Item titles, not headings with text.
            yield _Unit(section, "", blocks[i:end])
            i = end
            continue
        start = i
        i = _skip_short(blocks, i, end)
        if _introduces_table(blocks, i, end):
            i = _skip_short(blocks, i + 1, end)
        for block in blocks[start:i]:
            if not block.is_short or block.lines[0][0] in listed:
                continue
            if _NOTE.match(block.text):
                note, subheading = block.text, ""
            elif block.title:
                subheading = block.title
                if _AUDIT_REPORT.match(subheading):  # It follows the last note.
                    note = ""
        label = ", ".join(filter(None, (note, subheading)))
        if i < end and blocks[i].is_row:
            stop = _table_end(blocks, i, end)
            header = _table_header(blocks[start:stop])
        else:
            stop, header = i, []
            while (
                stop < end
                and not blocks[stop].is_row
                and not blocks[stop].is_short
                and not _introduces_table(blocks, stop, end)
            ):
                stop += 1
        yield _Unit(section, label, blocks[start:stop], header)
        i = stop


def _listed_notes(blocks: list[_Block]) -> set[int]:
    """Lines that name a note in a list of notes, not at the start of one."""
    return {
        block.lines[0][0]
        for block, after in zip(blocks, blocks[1:])
        if _NOTE.match(block.text)
        and (_NOTE.match(after.text) or _PAGE_NUMBER.fullmatch(after.text))
    }


def _skip_short(blocks: list[_Block], i: int, end: int) -> int:
    while i < end and blocks[i].is_short:
        i += 1
    return i


def _introduces_table(blocks: list[_Block], i: int, end: int) -> bool:
    """A sentence such as "The following table shows..." right above a table."""
    if i >= end or blocks[i].is_row or blocks[i].is_short:
        return False
    text = blocks[i].text
    if len(text.split()) > 60 or not _TABLE_INTRO.search(text):
        return False
    after = _skip_short(blocks, i + 1, end)
    return after < end and blocks[after].is_row


def _table_end(blocks: list[_Block], i: int, end: int) -> int:
    """The index after the last row of the table whose first row is at `i`."""
    seen_data = False
    stop = i
    while True:
        row = _skip_short(blocks, stop, end)
        if row == end or not blocks[row].is_row:
            return stop  # Text follows, so any short lines are its headings.
        if seen_data and not blocks[row].has_data:
            return stop  # New column headings start another table.
        seen_data = seen_data or blocks[row].has_data
        stop = row + 1


def _table_header(blocks: list[_Block]) -> list[Line]:
    """The lines above the first row of values, without the introduction."""
    first_data = next((i for i, b in enumerate(blocks) if b.has_data), None)
    if first_data is None:  # A table of words: only its titles can be repeated.
        first_data = next(i for i, b in enumerate(blocks) if b.is_row)
    above = blocks[:first_data]
    # A short line between the column headings and the values, such as "Net
    # sales:", labels a group of rows. It belongs to them, unless it's a unit.
    while above and above[-1].is_short and not _UNITS_OR_PERIOD.match(above[-1].text):
        if not any(b.is_row for b in above):
            break
        above = above[:-1]
    lines = [ln for b in above if b.is_row or b.is_short for ln in b.lines]
    while sum(tokens.count(text) for _, text in lines) > MAX_REPEATED_TOKENS:
        lines = lines[1:]  # The lines closest to the values matter most.
    return lines


# --- Building passages -------------------------------------------------------


def split(document: Document) -> list[Passage]:
    """Passages that never cross an Item, a heading or a table's edge."""
    passages: list[Passage] = []
    for unit in _units(_blocks(document)):
        passages.extend(_pack(document.source, unit))
    return passages


def split_without_label(document: Document) -> list[Passage]:
    """The same passages without the line that names the company, period and
    section. Only for scoring: it separates what the line adds from what the
    cuts add. Headings repeated on a long table's parts stay."""
    return [
        p.model_copy(update={"heading": "\n".join(p.heading.split("\n")[1:])})
        for p in split(document)
    ]


def _pack(source: Source, unit: _Unit) -> Iterator[Passage]:
    """Fill passages up to the limit, cutting between blocks."""
    where = _where(source, unit)
    repeated = "\n".join([where, *(text for _, text in unit.header)])
    heading = where
    batch: list[_Block] = []

    def room() -> int:
        return MAX_TOKENS - tokens.SPECIAL_TOKENS - tokens.count(heading)

    def passage(blocks: list[_Block]) -> Passage:
        lines = [line for b in blocks for line in b.lines]
        return Passage(
            source=source,
            section=unit.section,
            subheading=unit.subheading,
            heading=heading,
            text="\n".join(text for _, text in lines),
            line_numbers=tuple(n for n, _ in lines),
        )

    # Later parts have the longest heading, so pieces that fit there fit anywhere.
    largest = MAX_TOKENS - tokens.SPECIAL_TOKENS - tokens.count(repeated)
    for block in (piece for b in unit.blocks for piece in _pieces(b, largest)):
        if batch and _size([*batch, block]) > room():
            # A group label goes with the rows below it, not those above.
            keep = len(batch)
            while keep > 1 and batch[keep - 1].is_short:
                keep -= 1
            carried = batch[keep:]
            if all(b.is_short for b in batch) or _size([*carried, block]) > largest:
                keep, carried = len(batch), []
            yield passage(batch[:keep])
            heading, batch = repeated, carried
        batch.append(block)
    yield passage(batch)


def _where(source: Source, unit: _Unit) -> str:
    """Names the company, period and place, which the text itself rarely does."""
    form = "earnings release" if source.form.startswith("8-K") else source.form
    period = f"{source.period_end:%B} {source.period_end.day}, {source.period_end.year}"
    parts = [f"{source.ticker} {form}, period ended {period}", unit.section]
    return " | ".join(filter(None, [*parts, unit.subheading]))


def _size(blocks: list[_Block]) -> int:
    return sum(tokens.count(text) for b in blocks for _, text in b.lines)


def _pieces(block: _Block, limit: int) -> Iterator[_Block]:
    """The block itself, or parts of it if it is too long for one passage."""
    if _size([block]) <= limit:
        yield block
        return
    batch: list[Line] = []
    used = 0
    for number, text in (part for ln in block.lines for part in _cut(ln, limit)):
        size = tokens.count(text)
        if batch and used + size > limit:
            yield _Block(tuple(batch), block.section)
            batch, used = [], 0
        if batch and batch[-1][0] == number:
            batch[-1] = (number, f"{batch[-1][1]} {text}")
        else:
            batch.append((number, text))
        used += size
    yield _Block(tuple(batch), block.section)


def _cut(line: Line, limit: int) -> Iterator[Line]:
    """A long line's sentences, or its words if a sentence is itself too long."""
    number, text = line
    if tokens.count(text) <= limit:
        yield line
        return
    for sentence in re.split(r"(?<=[.;:]) ", text):
        if tokens.count(sentence) <= limit:
            yield number, sentence
        else:
            yield from ((number, word) for word in sentence.split())
