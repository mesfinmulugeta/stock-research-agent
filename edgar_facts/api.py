"""The public lookup function. It connects the concept map, the SEC source and
the resolver; the rules themselves live in those modules."""

from __future__ import annotations

from datetime import date

from . import source
from .concepts import (
    ALL_CONCEPTS,
    BANK,
    NOT_APPLICABLE_TO_BANKS,
    NOT_APPLICABLE_TO_STANDARD,
    STANDARD,
    Concept,
    is_bank,
)
from .models import Fact, MissingFact, MissingReason
from .resolve import resolve


def get_facts(
    ticker: str,
    concept: str,
    periods: int = 1,
    *,
    as_of: date | str | None = None,
) -> list[Fact | MissingFact]:
    """Look up one measure for a company's most recent fiscal years.

    Args:
        ticker: Stock ticker, e.g. "AAPL".
        concept: One of our concept names, e.g. "revenue" or "total_debt".
            concepts.py has the full list.
        periods: How many fiscal years, counting back from the latest 10-K.
        as_of: Use only 10-Ks filed on or before this date (YYYY-MM-DD). Pass
            it whenever a result must be repeatable, such as when checking a
            memo; otherwise a newly filed 10-K changes the answer.

    Returns:
        One record per fiscal year, newest first. Each is a `Fact`, or a
        `MissingFact` giving the reason. If the problem isn't tied to a year
        (unknown concept, wrong type of company, no 10-Ks at all), the list has
        a single `MissingFact` with no fiscal year.

        When several 10-Ks report a year, the newest one that has the value is
        used, so restated figures replace the originals.

    Raises:
        ValueError: `periods` is below 1 or `as_of` isn't a valid date.
        IdentityMissingError: EDGAR_IDENTITY isn't set.
        edgar.exceptions.EdgarError: unknown ticker, or the SEC request failed.
    """
    if periods < 1:
        raise ValueError("periods must be at least 1")
    if isinstance(as_of, str):
        as_of = date.fromisoformat(as_of)
    ticker = ticker.upper()

    def missing(reason: MissingReason, explanation: str) -> list[Fact | MissingFact]:
        return [
            MissingFact(
                ticker=ticker, concept=concept, reason=reason, explanation=explanation
            )
        ]

    if concept not in ALL_CONCEPTS:
        known = ", ".join(sorted(ALL_CONCEPTS))
        return missing(
            MissingReason.UNKNOWN_CONCEPT, f"Not in our concept map. Known: {known}."
        )

    company = source.find_10ks(ticker, as_of)
    bank = is_bank(company.sic)
    not_applicable = NOT_APPLICABLE_TO_BANKS if bank else NOT_APPLICABLE_TO_STANDARD
    if concept in not_applicable:
        return missing(
            MissingReason.NOT_APPLICABLE,
            f"Not used for this type of company: {not_applicable[concept]}.",
        )

    entry = (BANK if bank else STANDARD)[concept]
    filings = _Filings(company.refs)
    latest = filings.get(0)
    if latest is None:
        return missing(MissingReason.NO_FILING, "No 10-K with XBRL data was found.")
    return [
        _for_year(filings, ticker, concept, entry, latest.fiscal_year - back)
        for back in range(periods)
    ]


class _Filings:
    """A company's 10-Ks, newest first, each downloaded only when needed."""

    def __init__(self, refs: tuple) -> None:
        self._refs = refs

    def get(self, index: int):
        """The filing at `index`, or None past the end or without XBRL."""
        return source.load(self._refs[index]) if index < len(self._refs) else None


def _for_year(
    filings: _Filings, ticker: str, name: str, concept: Concept, fiscal_year: int
) -> Fact | MissingFact:
    """Try each 10-K that could cover the year, from the newest to the year's own.

    Later 10-Ks repeat a year for comparison, but not in full: income statements
    go back three years and balance sheets only two. A conflict ends the search,
    because an older filing can't settle it.
    """
    result: MissingFact | None = None
    index = 0
    while (filing := filings.get(index)) and filing.fiscal_year >= fiscal_year:
        record = resolve(filing, ticker, name, concept, fiscal_year)
        if (
            isinstance(record, Fact)
            or record.reason is MissingReason.CONFLICTING_VALUES
        ):
            return record
        result = record  # The year's own 10-K, tried last, explains it best.
        index += 1
    return result or MissingFact(
        ticker=ticker,
        concept=name,
        fiscal_year=fiscal_year,
        reason=MissingReason.NO_FILING,
        explanation=f"No 10-K with XBRL data covers FY{fiscal_year}.",
    )
