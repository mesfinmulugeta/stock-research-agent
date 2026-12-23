"""get_facts against saved filings: the hand-checked values, the known traps,
and what happens when there is no answer."""

from datetime import date

import pytest

from edgar_facts import get_facts

from .expected import AS_OF, VALUES, M, check, expected_id

pytestmark = pytest.mark.usefixtures("offline")


@pytest.mark.parametrize("expected", VALUES, ids=expected_id)
def test_matches_hand_checked_value(expected):
    check(get_facts, expected)


# Wrong values the data pack returned (see the Gaps sections in notes/).
@pytest.mark.parametrize(
    ("ticker", "concept", "wrong"),
    [
        ("AAPL", "total_debt", 78_114 * M),  # leaves out commercial paper
        ("MU", "total_debt", 2_792 * M),  # leaves out finance leases
        ("COF", "revenue", 8_062 * M),  # fee income only
        ("COF", "cash", 62_093 * M),  # includes restricted cash
        ("COF", "total_debt", 1_087 * M),  # short-term only
    ],
)
def test_data_pack_errors_are_not_repeated(ticker, concept, wrong):
    [record] = get_facts(ticker, concept, as_of=AS_OF)
    assert record.status == "found" and record.value != wrong


def test_sum_lists_the_lines_it_combined():
    [record] = get_facts("COF", "revenue", as_of=AS_OF)
    assert [(ln.name, ln.value) for ln in record.lines] == [
        ("us-gaap:InterestIncomeExpenseNet", 42_878 * M),
        ("us-gaap:NoninterestIncome", 10_556 * M),
    ]


def test_record_carries_full_provenance():
    [record] = get_facts("aapl", "revenue", as_of=AS_OF)
    assert record.model_dump() == {
        "status": "found",
        "ticker": "AAPL",
        "concept": "revenue",
        "value": 478_834 * M,
        "unit": "USD",
        "period_start": date(2025, 9, 28),
        "period_end": date(2026, 9, 26),
        "fiscal_year": 2026,
        "fiscal_quarter": None,
        "form": "10-K",
        "filed": date(2026, 11, 3),
        "accession": "0000320193-26-000026",
        "lines": (
            {
                "name": "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax",
                "value": 478_834 * M,
            },
        ),
    }


def test_units():
    units = {
        c: get_facts("COF", c, as_of=AS_OF)[0].unit
        for c in ("revenue", "eps_diluted", "shares_cover", "cet1_ratio")
    }
    assert units == {
        "revenue": "USD",
        "eps_diluted": "USD/shares",
        "shares_cover": "shares",
        "cet1_ratio": "pure",
    }


def test_53_week_year_is_a_full_year():
    [record] = get_facts("MU", "revenue", as_of=AS_OF)
    assert (record.period_end - record.period_start).days + 1 == 371


def test_older_balance_sheet_comes_from_the_older_10k():
    records = get_facts("AAPL", "cash", 3, as_of=AS_OF)
    assert [r.fiscal_year for r in records] == [2026, 2025, 2024]
    assert [r.accession for r in records] == [
        "0000320193-26-000026",
        "0000320193-26-000026",
        "0000320193-25-000079",
    ]


def test_cover_share_count_is_dated_and_labeled_by_its_10k():
    [record] = get_facts("AAPL", "shares_cover", as_of=AS_OF)
    assert (record.period_end, record.fiscal_year) == (date(2026, 10, 23), 2026)


def test_as_of_hides_later_filings():
    [record] = get_facts("AAPL", "revenue", as_of="2026-11-02")
    assert (record.fiscal_year, record.accession) == (2025, "0000320193-25-000079")


# --- No answer ---------------------------------------------------------------


def test_line_the_company_does_not_report_is_missing():
    # Apple doesn't show interest expense separately (see notes/AAPL.md, Gaps).
    [record] = get_facts("AAPL", "interest_expense", as_of=AS_OF)
    assert (record.status, record.reason) == ("missing", "not_tagged")
    assert record.accession == "0000320193-26-000026"
    assert record.lines_tried == (
        "us-gaap:InterestExpense",
        "us-gaap:InterestExpenseNonoperating",
    )


def test_unknown_concept():
    [record] = get_facts("AAPL", "ebitda", periods=3)
    assert (record.reason, record.fiscal_year) == ("unknown_concept", None)


@pytest.mark.parametrize(
    ("ticker", "concept"), [("COF", "gross_profit"), ("AAPL", "cet1_ratio")]
)
def test_not_applicable(ticker, concept):
    [record] = get_facts(ticker, concept, as_of=AS_OF)
    assert record.reason == "not_applicable"


def test_no_filing():
    [record] = get_facts("AAPL", "revenue", as_of="2001-01-01")
    assert record.reason == "no_filing"


def test_year_before_the_oldest_filing():
    record = get_facts("AAPL", "cash", 6, as_of=AS_OF)[-1]
    assert (record.fiscal_year, record.status) == (2021, "missing")


@pytest.mark.parametrize("kwargs", [{"periods": 0}, {"as_of": "last week"}])
def test_bad_arguments_raise(kwargs):
    with pytest.raises(ValueError):
        get_facts("AAPL", "revenue", **kwargs)
