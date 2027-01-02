"""The offline parts of scripts/fetch_filings.py: text and filing selection."""

import json
from datetime import date
from types import SimpleNamespace

import pytest

from scripts.fetch_filings import (
    html_to_text,
    latest_earnings_8k,
    latest_10k_filed,
    newer_10qs,
    release_period_end,
)

AS_OF = date(2026, 12, 16)


def filing(form, filed, items=""):
    return SimpleNamespace(form=form, filing_date=date.fromisoformat(filed), items=items)


def test_text_has_one_line_per_block_and_table_row():
    html = """<?xml version="1.0" encoding="utf-8"?><html><head><title>x</title></head>
    <body><div style="display: none"><ix:header>hidden</ix:header></div>
    <p>Net&nbsp;sales <b>rose</b>
    in 2026.</p><div>First<br/>Second</div>
    <table><tr><td><div>Total net</div><div>sales</div></td><td></td><td>$</td>
    <td><ix:nonfraction>478,834</ix:nonfraction></td></tr>
    <tr><td></td></tr></table>after</body></html>"""
    assert html_to_text(html).split("\n\n") == [
        "Net sales rose in 2026.",
        "First",
        "Second",
        "Total net sales | $ | 478,834",
        "after\n",
    ]


def test_10qs_are_those_between_the_10k_and_the_cutoff():
    filings = [
        filing("10-Q", "2026-12-17"),
        filing("10-Q", "2026-11-19"),
        filing("8-K", "2026-08-26"),
        filing("10-Q", "2026-05-20"),
        filing("10-Q", "2026-02-25"),
    ]
    kept = newer_10qs(filings, date(2026, 2, 25), AS_OF)
    assert [str(f.filing_date) for f in kept] == ["2026-05-20", "2026-11-19"]


def test_release_is_the_latest_results_8k():
    filings = [
        filing("8-K", "2026-12-17", "2.02,9.01"),
        filing("8-K", "2026-12-01", "5.02"),
        filing("8-K", "2026-10-29", "2.02,9.01"),
        filing("8-K", "2026-07-30", "2.02,9.01"),
    ]
    assert str(latest_earnings_8k(filings, AS_OF).filing_date) == "2026-10-29"
    with pytest.raises(LookupError):
        latest_earnings_8k(filings[1:2], AS_OF)


def test_release_period_end_is_the_quarter_not_the_announcement():
    text = """October 29, 2026. Results for the quarter ended September 26, 2026.
    Balance sheet as of September 26, 2026 and at September 27, 2025."""
    assert release_period_end(text, date(2026, 10, 29)) == date(2026, 9, 26)
    with pytest.raises(ValueError):
        release_period_end("Results for the third quarter.", date(2026, 10, 29))


def test_10qs_follow_the_latest_10k_filed_by_the_cutoff(tmp_path):
    def save(year, filed):
        (tmp_path / f"X_{year}_10-K.json").write_text(json.dumps({"filed": filed}))

    with pytest.raises(LookupError, match="No 10-K"):
        latest_10k_filed(tmp_path, AS_OF)
    save(2026, "2026-02-25")
    assert latest_10k_filed(tmp_path, AS_OF) == date(2026, 2, 25)
    # Neither an older 10-K nor one after the cutoff changes which 10-Qs are saved.
    save(2025, "2025-02-26")
    save(2027, "2027-02-24")
    assert latest_10k_filed(tmp_path, AS_OF) == date(2026, 2, 25)
