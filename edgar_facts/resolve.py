"""Finds a concept's value in one filing. Pure functions, no network.

The rules here decide when a number is safe to return:
  - only values for the whole company, never a segment;
  - only the exact period asked for, never a nearby one;
  - sums only when every part is present;
  - when values disagree, neither is returned.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable
from datetime import date

from .concepts import Concept, Recipe, Timing
from .models import Fact, Filing, Line, MissingFact, MissingReason, RawFact

# A fiscal year is 52 or 53 weeks (364 or 371 days) or a calendar year.
_YEAR_DAYS = range(350, 381)


class _Conflict(Exception):
    """The filing contains values that should agree but don't."""


def resolve(
    filing: Filing, ticker: str, name: str, concept: Concept, fiscal_year: int
) -> Fact | MissingFact:
    """Look up one concept for one fiscal year in one filing.

    `filing` may be a later 10-K than the year's own, since each 10-K repeats
    earlier years for comparison. The result never mixes filings.
    """

    def missing(reason: MissingReason, explanation: str) -> MissingFact:
        return MissingFact(
            ticker=ticker,
            concept=name,
            fiscal_year=fiscal_year,
            reason=reason,
            explanation=explanation,
            accession=filing.accession,
            lines_tried=tuple(tried),
        )

    # dict.fromkeys removes repeats but keeps the order.
    tried = list(dict.fromkeys(ln for r in concept.recipes for ln in r.lines))

    period = fiscal_period(filing, fiscal_year)
    if period is None:
        return missing(
            MissingReason.NOT_TAGGED, f"This filing has no figures for FY{fiscal_year}."
        )
    candidates = _in_period(filing, concept.timing, fiscal_year, period)

    incomplete: list[str] = []
    try:
        for recipe in concept.recipes:
            found = {ln: _single_value(candidates, ln) for ln in recipe.lines}
            parts = [fact for fact in found.values() if fact is not None]
            if len(parts) == len(recipe.lines):
                _check_total(recipe, parts, candidates)
                return _to_fact(filing, ticker, name, fiscal_year, parts)
            if parts:
                absent = [ln for ln, fact in found.items() if fact is None]
                incomplete.append(f"{', '.join(absent)} not found")
    except _Conflict as conflict:
        return missing(MissingReason.CONFLICTING_VALUES, str(conflict))

    if incomplete:
        return missing(
            MissingReason.INCOMPLETE_SUM,
            "Only part of the sum was found, so a total would be too low: "
            + "; ".join(incomplete)
            + ".",
        )
    explanation = "None of the lines tried has a company-wide value for this period."
    if any(f.name in tried and f.dimensioned for f in filing.facts):
        explanation += " At least one appears only in a breakdown, such as by segment."
    return missing(MissingReason.NOT_TAGGED, explanation)


def fiscal_period(filing: Filing, fiscal_year: int) -> tuple[date, date] | None:
    """The exact first and last day of a fiscal year, as used in this filing.

    52/53-week years end on a different date each year, so the dates can't be
    computed. They are read from the filing: the most common year-long period
    ending about the right number of years before the filing's own year end.
    """
    years_back = filing.fiscal_year - fiscal_year
    if years_back < 0:
        return None
    periods = Counter(
        (f.start, f.end)
        for f in filing.facts
        if f.start is not None
        and not f.dimensioned
        and (f.end - f.start).days + 1 in _YEAR_DAYS
        and abs((filing.period_end - f.end).days - years_back * 365.25) <= 15
    )
    return periods.most_common(1)[0][0] if periods else None


def _in_period(
    filing: Filing, timing: Timing, fiscal_year: int, period: tuple[date, date]
) -> list[RawFact]:
    """The filing's company-wide facts whose dates fit the concept's timing."""
    start, end = period
    facts = [f for f in filing.facts if not f.dimensioned]
    if timing is Timing.YEAR:
        return [f for f in facts if (f.start, f.end) == (start, end)]
    if timing is Timing.YEAR_END:
        return [f for f in facts if f.start is None and f.end == end]
    # The cover date belongs only to the filing's own year.
    if fiscal_year != filing.fiscal_year:
        return []
    return [f for f in facts if f.start is None and f.end > end]


def _single_value(facts: Iterable[RawFact], line: str) -> RawFact | None:
    """The one value reported for a line, or None if there is none.

    Filings repeat the same figure in several places, sometimes rounded ("$2.0
    billion" in the text, 1,997 million in the table). Copies that agree within
    their stated rounding count as one, and the most precise is returned.
    """
    copies = [f for f in facts if f.name == line]
    if not copies:
        return None
    best = min(copies, key=_rounding)
    for other in copies:
        if other.unit != best.unit or abs(other.value - best.value) > _rounding(other):
            raise _Conflict(
                f"{line} is reported as both {best.value} {best.unit} "
                f"and {other.value} {other.unit}."
            )
    return best


def _rounding(fact: RawFact) -> float:
    """The largest error that the fact's stated rounding allows."""
    return 0.0 if fact.decimals is None else 0.5 * 10.0**-fact.decimals


def _check_total(
    recipe: Recipe, parts: list[RawFact], candidates: list[RawFact]
) -> None:
    """Raise if the parts can't be added, or disagree with the filing's total."""
    if len({f.unit for f in parts}) > 1:
        raise _Conflict(f"The parts have different units: {', '.join(recipe.lines)}.")
    if recipe.must_equal is None:
        return
    reported = _single_value(candidates, recipe.must_equal)
    if reported is None:
        return
    total = sum(f.value for f in parts)
    allowed = _rounding(reported) + sum(_rounding(f) for f in parts)
    if abs(total - reported.value) > allowed:
        raise _Conflict(
            f"{' + '.join(recipe.lines)} = {total}, but the filing reports "
            f"{recipe.must_equal} = {reported.value}."
        )


def _to_fact(
    filing: Filing, ticker: str, name: str, fiscal_year: int, parts: list[RawFact]
) -> Fact:
    """Build the public record from the raw facts that were used."""
    first = parts[0]
    return Fact(
        ticker=ticker,
        concept=name,
        value=first.value if len(parts) == 1 else sum(f.value for f in parts),
        unit=first.unit,
        period_start=first.start,
        period_end=first.end,
        fiscal_year=fiscal_year,
        form=filing.form,
        filed=filing.filed,
        accession=filing.accession,
        lines=tuple(Line(name=f.name, value=f.value) for f in parts),
    )
