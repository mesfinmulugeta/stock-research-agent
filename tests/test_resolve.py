"""The resolver's rules, on small made-up filings where one thing is wrong."""

from datetime import date

from edgar_facts.concepts import BANK, STANDARD
from edgar_facts.models import Filing, RawFact
from edgar_facts.resolve import resolve

START, END = date(2025, 1, 1), date(2025, 12, 31)


def flow(line, value, **kw):
    """A value for the whole year, in USD unless told otherwise."""
    return RawFact(
        **{"name": f"us-gaap:{line}", "value": value, "unit": "USD"}
        | {"start": START, "end": END}
        | kw
    )


def balance(line, value, **kw):
    """A value at year end."""
    return flow(line, value, start=None, **kw)


def lookup(concept, *facts, concepts=STANDARD, year=2025):
    """Resolve a concept in a filing that has these facts and a net income."""
    filing = Filing(
        accession="x",
        form="10-K",
        filed=date(2026, 2, 1),
        period_end=END,
        fiscal_year=2025,
        facts=(flow("NetIncomeLoss", 1), *facts),
    )
    return resolve(filing, "T", concept, concepts[concept], year)


def test_incomplete_sum_is_missing_not_too_low():
    # Apple's debt without its commercial paper line must not become 78,114.
    record = lookup(
        "total_debt",
        balance("LongTermDebtCurrent", 9_906),
        balance("LongTermDebtNoncurrent", 68_208),
        balance("LongTermDebt", 78_114),
    )
    assert record.reason == "incomplete_sum"
    assert "us-gaap:CommercialPaper" in record.explanation


def test_first_complete_recipe_wins():
    record = lookup(
        "total_debt",
        balance("LongTermDebtCurrent", 1),
        balance("DebtCurrent", 10),
        balance("LongTermDebtNoncurrent", 100),
    )
    assert record.value == 110


def test_zero_is_a_value():
    record = lookup(
        "total_debt", balance("DebtCurrent", 0), balance("LongTermDebtNoncurrent", 5)
    )
    assert record.value == 5 and len(record.lines) == 2


def test_segment_value_is_not_used():
    record = lookup("revenue", flow("Revenues", 40, dimensioned=True))
    assert record.reason == "not_tagged" and "breakdown" in record.explanation


def test_quarter_is_not_used_for_a_year():
    record = lookup("revenue", flow("Revenues", 25, start=date(2025, 10, 1)))
    assert record.reason == "not_tagged"


def test_other_year_is_not_used():
    prior = {"start": date(2024, 1, 1), "end": date(2024, 12, 31)}
    assert lookup("revenue", flow("Revenues", 9, **prior)).reason == "not_tagged"


def test_later_year_than_the_filing():
    assert lookup("revenue", flow("Revenues", 9), year=2026).reason == "not_tagged"


def test_equal_duplicates_count_once():
    assert lookup("revenue", flow("Revenues", 9), flow("Revenues", 9)).value == 9


def test_rounded_duplicate_agrees_and_precise_value_wins():
    rounded = balance("InventoryNet", 2_000_000_000, decimals=-8)
    precise = balance("InventoryNet", 1_997_000_000, decimals=-6)
    assert lookup("inventory", rounded, precise).value == 1_997_000_000


def test_different_duplicates_conflict():
    record = lookup("revenue", flow("Revenues", 9), flow("Revenues", 10))
    assert record.reason == "conflicting_values"


def test_bank_revenue_must_match_reported_total():
    parts = flow("InterestIncomeExpenseNet", 80), flow("NoninterestIncome", 20)
    agrees = lookup("revenue", *parts, flow("Revenues", 100), concepts=BANK)
    differs = lookup("revenue", *parts, flow("Revenues", 90), concepts=BANK)
    untagged = lookup("revenue", *parts, concepts=BANK)
    assert agrees.value == untagged.value == 100
    assert differs.reason == "conflicting_values"


def test_mixed_units_are_not_added():
    record = lookup(
        "revenue",
        flow("InterestIncomeExpenseNet", 80),
        flow("NoninterestIncome", 20, unit="EUR"),
        concepts=BANK,
    )
    assert record.reason == "conflicting_values"
