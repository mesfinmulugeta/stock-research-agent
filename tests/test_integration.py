"""The hand-checked values again, live from the SEC.

This also covers what the offline tests skip: finding the filings and reading
them through EdgarTools. Run with `pytest -m integration`; add e.g. `-k COF` for
one company.
"""

import os

import pytest

from edgar_facts import get_facts

from .expected import VALUES, check, expected_id

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(
        not os.environ.get("EDGAR_IDENTITY"), reason="EDGAR_IDENTITY is not set"
    ),
]


@pytest.mark.parametrize("expected", VALUES, ids=expected_id)
def test_matches_hand_checked_value(expected):
    check(get_facts, expected)


def test_unknown_ticker_raises_instead_of_reporting_missing():
    from edgar.exceptions import EdgarError

    with pytest.raises(EdgarError):
        get_facts("NOTATICKER", "revenue")
