"""The records this package returns, and the raw filing data they are built from.

In XBRL, a *fact* is one reported value plus everything needed to interpret
it: which line it is, its unit and its period. A bare number such as 478,834
can't be checked. "Net sales, USD, 2025-09-28 to 2026-09-26, from filing
0000320193-26-000026" can. `Fact` keeps those parts together so that the
verifier can trace each number in a memo.
"""

from __future__ import annotations

from datetime import date
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict


class _Record(BaseModel):
    """Base for all records: immutable, and strict about unknown fields."""

    model_config = ConfigDict(frozen=True, extra="forbid")


# --- What get_facts returns -------------------------------------------------


class Line(_Record):
    """One XBRL line that contributed to a value.

    `name` is the full XBRL name, e.g. "us-gaap:NetIncomeLoss". The prefix is
    the vocabulary the line comes from: "us-gaap" and "dei" are shared by all
    companies, while a prefix such as "cof" marks a company's own line.
    """

    name: str
    value: int | float


class Fact(_Record):
    """A value found in one filing, with its full provenance.

    Money is in whole dollars, not millions. Ratios are fractions (0.143 means
    14.3%).
    """

    status: Literal["found"] = "found"
    ticker: str
    concept: str
    """Our name for the measure, e.g. "revenue". See concepts.py."""
    value: int | float
    unit: str
    """"USD", "shares", "USD/shares" or "pure" (a ratio)."""
    period_start: date | None
    """None for values at a point in time, such as cash or debt."""
    period_end: date
    fiscal_year: int
    """The company's own label. NVDA's year ended January 2026 is 2026."""
    fiscal_quarter: int | None = None
    """None for a full year. Always None for now: only 10-Ks are read."""
    form: str
    filed: date
    accession: str
    """The SEC's unique ID for the filing the value came from."""
    lines: tuple[Line, ...]
    """Every line used: one for a reported value, several for a sum."""


class MissingReason(StrEnum):
    """Why a value could not be returned."""

    UNKNOWN_CONCEPT = "unknown_concept"
    """The concept isn't in our map, so nothing was looked up."""
    NOT_APPLICABLE = "not_applicable"
    """The measure doesn't fit this type of company, e.g. a bank's gross profit."""
    NO_FILING = "no_filing"
    """No 10-K covers the period."""
    NOT_TAGGED = "not_tagged"
    """The filing has none of the lines we look for, for this period."""
    INCOMPLETE_SUM = "incomplete_sum"
    """Only some parts of a sum were found, so a total would be too low."""
    CONFLICTING_VALUES = "conflicting_values"
    """The filing gives values that disagree, and we won't pick one."""


class MissingFact(_Record):
    """An explicit "not found", returned where a `Fact` would have been.

    This exists because a silent gap is dangerous: a reader fills it with the
    nearest similar number. Network failures are *not* reported this way. They
    raise, because "the SEC didn't answer" doesn't mean "not in the filing".
    """

    status: Literal["missing"] = "missing"
    ticker: str
    concept: str
    fiscal_year: int | None = None
    """None when the problem isn't tied to one year, e.g. an unknown concept."""
    reason: MissingReason
    explanation: str
    accession: str | None = None
    """The filing that was searched, if one was."""
    lines_tried: tuple[str, ...] = ()


# --- Raw filing data (source.py produces it, resolve.py reads it) -----------


class RawFact(_Record):
    """One tagged value exactly as it appears in a filing."""

    name: str
    value: int | float
    unit: str
    start: date | None = None
    end: date
    decimals: int | None = None
    """Rounding, in XBRL's terms: -6 means to the nearest million. None = exact."""
    dimensioned: bool = False
    """True if the value covers only part of the company, such as a segment."""


class Filing(_Record):
    """One 10-K: its identity plus its tagged values."""

    accession: str
    form: str
    filed: date
    period_end: date
    fiscal_year: int
    facts: tuple[RawFact, ...]
