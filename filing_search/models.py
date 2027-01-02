"""The records this package works with: a filing's text, and passages cut from it."""

from __future__ import annotations

from datetime import date

from pydantic import BaseModel, ConfigDict

from . import tokens


class _Record(BaseModel):
    """Base for all records: immutable, and strict about unknown fields."""

    model_config = ConfigDict(frozen=True, extra="forbid")


class Source(_Record):
    """Which filing a passage comes from."""

    ticker: str
    form: str
    """"10-K", "10-Q" or "8-K EX-99.1" (an earnings release)."""
    fiscal_year: int
    """The company's own label. NVDA's quarter ended April 2026 is in 2027."""
    period_end: date
    filed: date
    accession: str
    file: str
    """Path of the .txt, from the repo root."""


class Passage(_Record):
    """A piece of a filing small enough to embed."""

    source: Source
    section: str
    """Item, with its Part in a 10-Q, or "Earnings release"."""
    subheading: str
    """The nearest heading above, or "" if none was recognized."""
    heading: str
    """Text added in front for the model, such as a table's title repeated on
    its second part. It isn't at `line_numbers`, so it never counts as found."""
    text: str
    """One line per entry in `line_numbers`. A long line may be cut."""
    line_numbers: tuple[int, ...]
    """Lines in the .txt, counted from 1."""

    @property
    def line_start(self) -> int:
        return self.line_numbers[0]

    @property
    def line_end(self) -> int:
        return self.line_numbers[-1]

    @property
    def embedded_text(self) -> str:
        """Exactly what the model reads."""
        return f"{self.heading}\n{self.text}" if self.heading else self.text

    @property
    def token_count(self) -> int:
        return tokens.count(self.embedded_text) + tokens.SPECIAL_TOKENS

    @property
    def citation(self) -> str:
        """The form in spec/memo-spec.md section 3, e.g.
        [10-Q 2026-09-30, Part I Item 2, l.2329-2345]."""
        lines = f"l.{self.line_start}"
        if self.line_end != self.line_start:
            lines += f"-{self.line_end}"
        if self.source.form == "10-K":
            return f"[10-K FY{self.source.fiscal_year}, {self.section}, {lines}]"
        if self.source.form == "10-Q":
            return f"[10-Q {self.source.period_end}, {self.section}, {lines}]"
        return f"[release {self.source.period_end}, {lines}]"


class Result(_Record):
    """One passage a search returned."""

    passage: Passage
    score: float
    """Similarity to the question, or the reranker's score, which has another
    scale. It ranks passages; it isn't the chance that one holds the answer."""
    searched: str
    """What the index was searched for: the question, with any terms added."""
