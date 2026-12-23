"""Traceable financial facts from SEC 10-K filings.

Every number this package returns names the filing and the XBRL lines it came
from. When it can't find a number, it says so and gives the reason. It never
returns a similar line in place of the one asked for.

    from edgar_facts import get_facts

    for record in get_facts("COF", "revenue", periods=3):
        if record.status == "found":
            print(record.fiscal_year, record.value, record.accession)
        else:
            print(record.fiscal_year, record.reason, record.explanation)

See docs/design.md section 3.11 for the background: what XBRL is, and what
"fact" and "concept" mean here.
"""

from .api import get_facts
from .models import Fact, Line, MissingFact, MissingReason

__all__ = ["Fact", "Line", "MissingFact", "MissingReason", "get_facts"]
