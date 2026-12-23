"""Saves the raw facts the offline tests need, taken from real 10-Ks.

Run by hand, from the repo root, only when a line is added to concepts.py:

    python -m tests.make_fixtures AAPL

A full filing has over 1,000 facts. This keeps the lines in the concept map,
plus the TRAPS: lines that look right but aren't, which the tests check are
never returned. Values are copied exactly as filed.
"""

import json
import sys
from datetime import date
from pathlib import Path

from edgar_facts import source
from edgar_facts.concepts import BANK, STANDARD

FIXTURES = Path(__file__).parent / "fixtures"
AS_OF = date(2026, 12, 16)
FILINGS_PER_COMPANY = 2  # The second one covers older balance sheets.

TRAPS = {
    "us-gaap:LongTermDebt",
    "us-gaap:CommonStockSharesIssued",
    "us-gaap:CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents",
    "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax",
}


def wanted_lines() -> set[str]:
    """Every XBRL line the concept map mentions, plus the traps."""
    recipes = [
        r for m in (STANDARD, BANK) for concept in m.values() for r in concept.recipes
    ]
    lines = {line for r in recipes for line in r.lines}
    return lines | TRAPS | {r.must_equal for r in recipes if r.must_equal}


def main(ticker: str) -> None:
    """Write tests/fixtures/<ticker>.json."""
    company = source.find_10ks(ticker, AS_OF)
    keep = wanted_lines()
    filings = []
    for ref in company.refs[:FILINGS_PER_COMPANY]:
        filing = source.load(ref)
        facts = tuple(dict.fromkeys(f for f in filing.facts if f.name in keep))
        filings.append(filing.model_copy(update={"facts": facts}))
    data = {
        "sic": company.sic,
        "filings": [
            f.model_dump(mode="json", exclude_defaults=True) for f in filings
        ],
    }
    path = FIXTURES / f"{ticker}.json"
    path.write_text(json.dumps(data, indent=1) + "\n")
    print(path, [len(f.facts) for f in filings], path.stat().st_size)


if __name__ == "__main__":
    main(sys.argv[1].upper())
