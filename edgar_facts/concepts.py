"""The concept map: which XBRL lines answer each of our questions.

A *concept* here is our own name for a measure, such as "revenue". XBRL also
uses the word, for a single tag such as `us-gaap:Revenues`. To avoid confusion,
this package calls the XBRL ones *lines*.

The map is needed because companies tag the same idea differently. Apple and
Micron report revenue as `RevenueFromContractWithCustomerExcludingAssessedTax`;
NVIDIA uses `Revenues`. On Capital One's filing, Apple's line exists too, but
there it means only fee income (8,062 of 53,434, in $ millions).

This file is data, with no lookup logic. To support a new company, find the
line it uses in its 10-K and add a recipe here, with a test.

How to read an entry:
  - Recipes are tried in order, and the first complete one wins.
  - A recipe with several lines is a sum, and every line must be present.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Timing(Enum):
    """Which date or dates a concept's value refers to."""

    YEAR = "year"
    """Accumulated over the fiscal year: income statement and cash flow items."""
    YEAR_END = "year_end"
    """Measured on the last day of the fiscal year: balance sheet items."""
    COVER = "cover"
    """Measured on the date printed on the 10-K cover, weeks after year end."""


@dataclass(frozen=True)
class Recipe:
    """One way to obtain a value: a single line, or the sum of several.

    `must_equal` names a line that, *if the filing has it*, must agree with the
    result. It guards sums we compute ourselves; it is never used as a value.
    """

    lines: tuple[str, ...]
    must_equal: str | None = None


@dataclass(frozen=True)
class Concept:
    """A measure we can look up: when it is measured, and how to find it."""

    timing: Timing
    recipes: tuple[Recipe, ...]


def _one_of(timing: Timing, *lines: str) -> Concept:
    """A concept answered by a single line; alternatives are tried in order."""
    return Concept(timing, tuple(Recipe((line,)) for line in lines))


# Concepts found the same way for every type of company.
_SHARED: dict[str, Concept] = {
    "net_income": _one_of(Timing.YEAR, "us-gaap:NetIncomeLoss"),
    "eps_diluted": _one_of(Timing.YEAR, "us-gaap:EarningsPerShareDiluted"),
    # Differs from eps_diluted when part of the business was sold. COF 2025:
    # 3.36 continuing, 4.03 in total.
    "eps_diluted_continuing": _one_of(
        Timing.YEAR, "us-gaap:IncomeLossFromContinuingOperationsPerDilutedShare"
    ),
    # Cash paid, from the cash flow statement. The equity statement and MD&A
    # report slightly different buyback figures.
    "buybacks": _one_of(Timing.YEAR, "us-gaap:PaymentsForRepurchaseOfCommonStock"),
    "shares_cover": _one_of(Timing.COVER, "dei:EntityCommonStockSharesOutstanding"),
    # CommonStockSharesIssued is not a fallback: it can include treasury stock.
    "shares_period_end": _one_of(
        Timing.YEAR_END, "us-gaap:CommonStockSharesOutstanding"
    ),
}

# Companies other than banks.
STANDARD: dict[str, Concept] = {
    **_SHARED,
    "revenue": _one_of(
        Timing.YEAR,
        "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax",  # AAPL, MU
        "us-gaap:Revenues",  # NVDA
    ),
    "gross_profit": _one_of(Timing.YEAR, "us-gaap:GrossProfit"),
    "operating_income": _one_of(Timing.YEAR, "us-gaap:OperatingIncomeLoss"),
    "interest_expense": _one_of(
        Timing.YEAR,
        "us-gaap:InterestExpense",
        "us-gaap:InterestExpenseNonoperating",
    ),
    "operating_cash_flow": _one_of(
        Timing.YEAR, "us-gaap:NetCashProvidedByUsedInOperatingActivities"
    ),
    "capex": _one_of(Timing.YEAR, "us-gaap:PaymentsToAcquirePropertyPlantAndEquipment"),
    "cash": _one_of(Timing.YEAR_END, "us-gaap:CashAndCashEquivalentsAtCarryingValue"),
    "inventory": _one_of(Timing.YEAR_END, "us-gaap:InventoryNet"),
    # Do not add us-gaap:LongTermDebt as a fallback. For Apple it is 78,114,
    # which leaves out 1,997 of commercial paper. That is the data pack's error.
    "total_debt": Concept(
        Timing.YEAR_END,
        (
            Recipe(("us-gaap:DebtAndCapitalLeaseObligations",)),  # MU
            Recipe(  # AAPL
                (
                    "us-gaap:CommercialPaper",
                    "us-gaap:LongTermDebtCurrent",
                    "us-gaap:LongTermDebtNoncurrent",
                )
            ),
            Recipe(("us-gaap:DebtCurrent", "us-gaap:LongTermDebtNoncurrent")),  # NVDA
        ),
    ),
}

# Banks. They earn interest on loans, so their statements have different lines.
# There is no fallback to STANDARD: a line that is right for Apple can be badly
# wrong for a bank. The lines come from COF, the only bank studied so far.
BANK: dict[str, Concept] = {
    **_SHARED,
    # What a bank earns on lending, after paying for its funding, plus its fees.
    "revenue": Concept(
        Timing.YEAR,
        (
            Recipe(
                ("us-gaap:InterestIncomeExpenseNet", "us-gaap:NoninterestIncome"),
                must_equal="us-gaap:Revenues",
            ),
        ),
    ),
    "net_interest_income": _one_of(Timing.YEAR, "us-gaap:InterestIncomeExpenseNet"),
    "noninterest_income": _one_of(Timing.YEAR, "us-gaap:NoninterestIncome"),
    "interest_expense": _one_of(Timing.YEAR, "us-gaap:InterestExpenseOperating"),
    # Money set aside this year for loans expected to go bad.
    "provision": _one_of(Timing.YEAR, "us-gaap:ProvisionForLoanLossesExpensed"),
    # Not CashCashEquivalentsRestrictedCash...: that adds restricted cash.
    "cash": _one_of(Timing.YEAR_END, "us-gaap:CashCashEquivalentsAndFederalFundsSold"),
    "deposits": _one_of(Timing.YEAR_END, "us-gaap:Deposits"),
    "total_debt": Concept(
        Timing.YEAR_END,
        (
            Recipe(("us-gaap:DebtAndCapitalLeaseObligations",)),
            Recipe(
                (
                    "us-gaap:ShortTermBorrowings",
                    "us-gaap:LongTermDebtAndCapitalLeaseObligations",
                )
            ),
        ),
    ),
    # Core capital as a share of risk-weighted assets: the main measure of a
    # bank's safety. This is Capital One's own line; other banks need their own.
    "cet1_ratio": _one_of(
        Timing.YEAR_END, "cof:CommonEquityTierOneCapitaltoRiskWeightedAssets"
    ),
}

_NO_FCF = "a bank's cash flows mix in lending and deposits, so this says little"
_BANK_ONLY = "this measure is only used for banks"

# Concepts we recognize but deliberately don't answer, with the reason. Every
# concept must appear either in a map or here, for both types of company.
NOT_APPLICABLE_TO_BANKS: dict[str, str] = {
    "gross_profit": "banks have no cost of goods sold",
    "operating_income": "banks don't report operating income",
    "inventory": "banks hold no inventory",
    "operating_cash_flow": _NO_FCF,
    "capex": _NO_FCF,
}
NOT_APPLICABLE_TO_STANDARD: dict[str, str] = {
    "net_interest_income": _BANK_ONLY,
    "noninterest_income": _BANK_ONLY,
    "provision": _BANK_ONLY,
    "deposits": _BANK_ONLY,
    "cet1_ratio": _BANK_ONLY,
}

ALL_CONCEPTS: frozenset[str] = frozenset(STANDARD) | frozenset(BANK)


def is_bank(sic: int | None) -> bool:
    """Whether an SEC industry code (SIC) is a bank or other lender.

    Uses 6000-6199, the same rule as check C9 in spec/memo-spec.md.
    """
    return sic is not None and 6000 <= sic <= 6199
