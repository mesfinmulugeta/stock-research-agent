"""Hand-checked values from notes/, used by both offline and integration tests.

These were read from the 10-K text by a person, before this library existed, so
they test it independently. The fixtures can't: they come from the same XBRL
the library reads. Don't "fix" a value here to make a test pass.

Money is in $ millions, as in the notes. `tolerance` is for values that the
notes give rounded.
"""

from typing import NamedTuple

AS_OF = "2026-12-16"
"""The project's price date. Pins the tests to the 10-Ks the notes were checked
against, so they keep passing when newer ones are filed."""

M = 1_000_000


class Expected(NamedTuple):
    """One hand-checked value and where in notes/ it is recorded."""

    ticker: str
    concept: str
    fiscal_year: int
    value: float
    where: str
    tolerance: float = 0


VALUES = [
    Expected("AAPL", "revenue", 2026, 478_834 * M, "AAPL check 1"),
    Expected("AAPL", "revenue", 2025, 416_161 * M, "AAPL check 2"),
    Expected("AAPL", "net_income", 2026, 132_175 * M, "AAPL inputs"),
    Expected("AAPL", "eps_diluted", 2026, 8.98, "AAPL check 4"),
    Expected("AAPL", "cash", 2026, 36_305 * M, "AAPL inputs"),
    Expected("AAPL", "total_debt", 2026, 80_111 * M, "AAPL inputs, check 8"),
    Expected("AAPL", "total_debt", 2025, (90_678 + 7_979) * M, "AAPL gaps"),
    Expected("AAPL", "buybacks", 2026, 86_390 * M, "AAPL check 7"),
    Expected("AAPL", "shares_cover", 2026, 14_532_182_000, "AAPL inputs"),
    Expected("NVDA", "revenue", 2026, 215_938 * M, "NVDA check 1"),
    Expected("NVDA", "revenue", 2025, 130_497 * M, "NVDA check 2"),
    Expected("NVDA", "net_income", 2026, 120_067 * M, "NVDA inputs"),
    Expected("NVDA", "eps_diluted", 2026, 4.90, "NVDA check 4"),
    Expected("NVDA", "cash", 2026, 10_605 * M, "NVDA inputs"),
    Expected("NVDA", "total_debt", 2026, 8_468 * M, "NVDA inputs"),
    Expected("NVDA", "inventory", 2026, 21_403 * M, "NVDA check 8"),
    Expected("NVDA", "inventory", 2025, 10_080 * M, "NVDA check 8"),
    Expected("NVDA", "shares_period_end", 2026, 24_304 * M, "NVDA inputs"),
    Expected("NVDA", "shares_cover", 2026, 24_300 * M, "NVDA inputs"),
    Expected("MU", "revenue", 2026, 133_188 * M, "MU check 1"),
    Expected("MU", "revenue", 2025, 37_378 * M, "MU check 2"),
    Expected("MU", "net_income", 2026, 84_969 * M, "MU inputs"),
    Expected("MU", "gross_profit", 2026, 107_504 * M, "MU check 3"),
    Expected("MU", "gross_profit", 2025, 14_873 * M, "MU check 3"),
    Expected("MU", "eps_diluted", 2026, 74.33, "MU check 4"),
    Expected("MU", "cash", 2026, 38_364 * M, "MU inputs"),
    Expected("MU", "total_debt", 2026, 5_179 * M, "MU inputs"),
    Expected("MU", "capex", 2026, 30_712 * M, "MU check 7"),
    Expected("MU", "capex", 2025, 15_857 * M, "MU check 7"),
    Expected("MU", "capex", 2024, 8_386 * M, "MU check 7"),
    Expected("MU", "inventory", 2026, 10_372 * M, "MU check 8"),
    Expected("MU", "inventory", 2025, 8_355 * M, "MU check 8"),
    Expected("MU", "shares_period_end", 2026, 1_131 * M, "MU inputs"),
    Expected("COF", "revenue", 2025, 53_434 * M, "COF check 1"),
    Expected("COF", "revenue", 2024, 39_112 * M, "COF check 2"),
    Expected("COF", "net_interest_income", 2025, 42_878 * M, "COF inputs"),
    Expected("COF", "noninterest_income", 2025, 10_556 * M, "COF inputs"),
    Expected("COF", "net_income", 2025, 2_453 * M, "COF inputs"),
    Expected("COF", "net_income", 2024, 4_750 * M, "COF check 2"),
    Expected("COF", "eps_diluted", 2025, 4.03, "COF check 2"),
    Expected("COF", "eps_diluted", 2024, 11.59, "COF check 2"),
    Expected("COF", "eps_diluted_continuing", 2025, 3.36, "COF patterns"),
    Expected("COF", "interest_expense", 2025, 15_818 * M, "COF gaps"),
    Expected("COF", "provision", 2025, 20_655 * M, "COF check 7"),
    Expected("COF", "cash", 2025, 57_434 * M, "COF inputs"),
    Expected("COF", "total_debt", 2025, 51_000 * M, "COF inputs"),
    Expected("COF", "cet1_ratio", 2025, 0.143, "COF check 8"),
    Expected("COF", "cet1_ratio", 2024, 0.135, "COF check 8"),
    Expected("COF", "cet1_ratio", 2023, 0.129, "COF check 8"),
    Expected("COF", "shares_period_end", 2025, 625.1 * M, "COF inputs", 0.05 * M),
    Expected("COF", "shares_cover", 2025, 621.9 * M, "COF inputs", 0.05 * M),
]

ACCESSIONS = {
    "AAPL": "0000320193-26-000026",
    "NVDA": "0001045810-26-000021",
    "MU": "0000723125-26-000023",
    "COF": "0000927628-26-000024",
}
"""The latest 10-K for each ticker, from the Inputs check in each notes file."""

LATEST_YEAR = {"AAPL": 2026, "NVDA": 2026, "MU": 2026, "COF": 2025}


def expected_id(e: Expected) -> str:
    """A readable test name, e.g. "COF-revenue-2025"."""
    return f"{e.ticker}-{e.concept}-{e.fiscal_year}"


def check(get_facts, e: Expected) -> None:
    """Look up one expected value and check it, its period label and its source."""
    periods = LATEST_YEAR[e.ticker] - e.fiscal_year + 1
    record = get_facts(e.ticker, e.concept, periods, as_of=AS_OF)[-1]
    assert record.status == "found", record
    assert record.fiscal_year == e.fiscal_year
    assert abs(record.value - e.value) <= e.tolerance, (record.value, e.where)
    assert record.lines and record.accession
    if periods == 1:
        assert record.accession == ACCESSIONS[e.ticker]
