"""Checks on the concept map itself."""

import pytest

import mcp_server
from edgar_facts.concepts import (
    ALL_CONCEPTS,
    BANK,
    NOT_APPLICABLE_TO_BANKS,
    NOT_APPLICABLE_TO_STANDARD,
    STANDARD,
    is_bank,
)


@pytest.mark.parametrize(
    ("concepts", "not_applicable"),
    [(BANK, NOT_APPLICABLE_TO_BANKS), (STANDARD, NOT_APPLICABLE_TO_STANDARD)],
)
def test_every_concept_is_mapped_or_explained(concepts, not_applicable):
    assert not set(concepts) & set(not_applicable)
    assert set(concepts) | set(not_applicable) == ALL_CONCEPTS


def test_lines_known_to_be_wrong_are_not_mapped():
    def lines(concept):
        return {line for recipe in concept.recipes for line in recipe.lines}

    assert "us-gaap:LongTermDebt" not in lines(STANDARD["total_debt"])
    assert "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax" not in lines(
        BANK["revenue"]
    )


def test_tool_description_lists_every_concept():
    for concept in ALL_CONCEPTS:
        assert concept in mcp_server.get_financial_facts.__doc__


@pytest.mark.parametrize(
    ("sic", "expected"),
    [(6021, True), (6199, True), (6200, False), (3571, False), (None, False)],
)
def test_is_bank(sic, expected):
    assert is_bank(sic) is expected
