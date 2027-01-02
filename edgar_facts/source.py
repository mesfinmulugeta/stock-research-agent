"""Reads 10-K filings from the SEC through the EdgarTools library.

This is the only module here that imports EdgarTools, so a change in that library
affects one file and everything else can be tested offline. We take only raw
tagged values from it, not its standardized statements: those drop the filing
ID and the XBRL line name (see notes/edgartools-benchmark.md).

The SEC asks automated clients to identify themselves. Set EDGAR_IDENTITY in
your shell ("Name email@example.com"); never write its value in this repo.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date
from typing import Any

from edgar import Company

from .models import Filing, RawFact


class IdentityMissingError(RuntimeError):
    """EDGAR_IDENTITY isn't set, so the SEC can't be contacted."""


@dataclass(frozen=True)
class CompanyFilings:
    """A company's industry code and its 10-Ks, newest first, not yet loaded."""

    sic: int | None
    refs: tuple[Any, ...]


def find_10ks(ticker: str, as_of: date | None = None) -> CompanyFilings:
    """List a company's 10-Ks, optionally only those filed by `as_of`.

    Amendments (10-K/A) are left out: many contain only part of the report.
    Raises EdgarTools' CompanyNotFoundError for an unknown ticker.
    """
    if not os.environ.get("EDGAR_IDENTITY"):
        # Checked here because EdgarTools would otherwise prompt for it, which
        # would hang the MCP server.
        raise IdentityMissingError(
            'Set EDGAR_IDENTITY in your shell, e.g. "Name email@example.com".'
        )
    company = Company(ticker)
    refs = [
        f
        for f in company.get_filings(form="10-K", amendments=False)
        if as_of is None or f.filing_date <= as_of
    ]
    refs.sort(key=lambda f: f.filing_date, reverse=True)
    return CompanyFilings(int(company.sic) if company.sic else None, tuple(refs))


def load(ref: Any) -> Filing | None:
    """Download and parse one filing. None if it has no XBRL (before about 2009).

    Parsed filings are kept in memory: a filing never changes once accepted, and
    looking up several concepts would otherwise parse the same one repeatedly.
    """
    accession = ref.accession_no
    if accession not in _parsed:
        _parsed[accession] = _parse(ref)
    return _parsed[accession]


_parsed: dict[str, Filing | None] = {}


def _parse(ref: Any) -> Filing | None:
    """Convert an EdgarTools filing into our own `Filing`."""
    xbrl = ref.xbrl()
    if xbrl is None:
        return None
    info = xbrl.entity_info
    units = {key: _unit_name(unit) for key, unit in xbrl.units.items()}
    return Filing(
        accession=ref.accession_no,
        form=ref.form,
        filed=ref.filing_date,
        period_end=date.fromisoformat(str(info["document_period_end_date"])),
        fiscal_year=int(info["fiscal_year"]),
        facts=tuple(
            _raw_fact(f, units)
            for f in xbrl.facts.get_facts()
            # Text blocks and values explicitly marked "nil" have no number.
            if f.get("numeric_value") is not None
            and not f.get("is_nil")
            and f.get("unit_ref") in units
        ),
    )


def _raw_fact(fact: dict[str, Any], units: dict[str, str]) -> RawFact:
    """Convert one EdgarTools fact, keeping only what we rely on.

    EdgarTools' own fiscal_year is ignored: it labels Apple's October 2026 share
    count as fiscal 2027, although it is on the cover of the fiscal 2026 10-K.
    """
    value = float(fact["value"])
    decimals = fact.get("decimals")
    return RawFact(
        name=fact["concept"],
        value=int(value) if value.is_integer() else value,
        unit=units[fact["unit_ref"]],
        start=fact.get("period_start"),
        end=fact.get("period_instant") or fact["period_end"],
        decimals=None if decimals in (None, "INF") else int(decimals),
        dimensioned=bool(fact.get("is_dimensioned")),
    )


def _unit_name(unit: dict[str, Any]) -> str:
    """A readable unit, e.g. "USD/shares".

    Each filing chooses its own unit IDs ("usd", "U_USD", ...), so the ID in the
    fact can't be used directly. The definition behind it is standard.
    """

    def short(measure: str) -> str:
        return measure.split(":")[-1]

    if unit.get("type") == "divide":
        return "/".join(
            "*".join(map(short, unit[side])) for side in ("numerator", "denominator")
        )
    return short(unit["measure"])
