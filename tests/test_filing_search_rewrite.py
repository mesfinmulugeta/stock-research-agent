"""Adding filing terms to a question. Offline, and no search results here."""

import json

import pytest

from filing_search.rewrite import (
    _contains,
    _long_name,
    _words,
    abbreviations,
    glossary,
    rewrite,
)
from filing_search.score import HOLDOUT


@pytest.mark.parametrize(
    "ticker, short, long",
    [
        ("MU", "MCBU", "Mobile and Client Business Unit"),
        ("MU", "AEBU", "Automotive and Embedded Business Unit"),
        ("COF", "OCC", "Office of the Comptroller of the Currency"),
        ("COF", "CECL", "current expected credit losses"),
        ("NVDA", "OEM", "original equipment manufacturers"),
        ("AAPL", "R&D", "research and development"),
    ],
)
def test_abbreviations_come_from_the_companys_own_filings(ticker, short, long):
    assert abbreviations(ticker)[short] == long


def test_abbreviations_are_per_company():
    assert "MCBU" not in abbreviations("NVDA")


def test_a_name_that_does_not_spell_the_abbreviation_is_refused():
    assert _long_name("FDIC", "insured by the Federal Deposit Insurance Corporation")
    assert _long_name("LPDDR", "Low-Power DRAM") == ""
    assert _long_name("MTEC", "first-out, LLC") == ""


@pytest.mark.parametrize(
    "ticker, question, expected",
    [
        ("MU", "How did mobile and client do?", "How did mobile and client do? (MCBU)"),
        ("MU", "How did AEBU do?", "How did AEBU do? (Automotive and Embedded Business Unit)"),
        # Every unit is called that, so it says nothing about which one.
        ("MU", "Which business unit grew?", "Which business unit grew?"),
        ("NVDA", "How did mobile and client do?", "How did mobile and client do?"),
    ],
)
def test_abbreviations_are_added_both_ways(ticker, question, expected):
    assert rewrite(question, ticker) == expected


def test_the_question_is_kept_and_terms_are_added():
    asked = "How many bad loans did the bank have?"
    assert rewrite(asked, "COF").startswith(f"{asked} (net charge-offs")


def test_plurals_and_possessives_match():
    assert "legal proceedings" in rewrite("Name the lawsuits.", "AAPL")
    assert "Chief Executive Officer" in rewrite("What is the CEO's pay?", "AAPL")


def test_only_whole_words_match():
    assert rewrite("Who rented the parental centre?", "AAPL").count("(") == 1
    assert rewrite("Is the parent current?", "AAPL") == "Is the parent current?"


def test_a_question_already_in_filing_language_is_left_alone():
    asked = "What were net charge-offs and the net charge-off rate?"
    assert rewrite(asked, "COF") == asked


def test_glossary_has_no_phrase_twice():
    phrases = [tuple(p) for found in glossary().values() for p in found]
    assert all(phrases)
    assert len(phrases) == len(set(phrases))


def test_glossary_does_not_copy_the_holdout_questions():
    """The first version did, which made rewriting look better than it is.

    These are the only phrases they may share: common words for the thing meant.
    """
    common = {
        "sell", "sold", "sold more", "new products", "factories", "machinery",
        "unsold", "car loans", "lend",
    }  # fmt: skip
    asked = [_words(q["question"]) for q in json.loads(HOLDOUT.read_text())]
    shared = {
        tuple(phrase)
        for phrases in glossary().values()
        for phrase in phrases
        if any(_contains(words, phrase) for words in asked)
    }
    assert shared == {tuple(_words(phrase)) for phrase in common}
