"""Both splitters, run on every saved filing. Offline: the tokenizer is in the repo."""

from collections import Counter
from functools import cache

import pytest

from filing_search import documents, naive, structured, tokens
from filing_search.settings import FILINGS, MAX_TOKENS, ROOT

FILES = sorted(p.stem for p in FILINGS.glob("*/*.txt"))
SPLITTERS = {"naive": naive.split, "structured": structured.split}

every_file = pytest.mark.parametrize("name", FILES)
both_splitters = pytest.mark.parametrize("splitter", SPLITTERS)


@cache
def document(name):
    loaded = documents.load(name.split("_")[0])
    return next(d for d in loaded if d.source.file.endswith(f"/{name}.txt"))


@cache
def passages(splitter, name):
    return SPLITTERS[splitter](document(name))


def containing(name, line):
    """The structured passages that hold a line."""
    return [p for p in passages("structured", name) if line in p.line_numbers]


# --- True of every passage ---------------------------------------------------


@every_file
@both_splitters
def test_no_passage_is_too_long_for_the_model(splitter, name):
    # Counted together, not as a sum of parts, to check that counts add up.
    for p in passages(splitter, name):
        assert tokens.count(p.embedded_text) + tokens.SPECIAL_TOKENS <= MAX_TOKENS


@every_file
@both_splitters
def test_text_is_what_the_file_says_at_those_lines(splitter, name):
    file_lines = (ROOT / document(name).source.file).read_text().split("\n")
    for p in passages(splitter, name):
        texts = p.text.split("\n")
        assert len(texts) == len(p.line_numbers)
        assert list(p.line_numbers) == sorted(set(p.line_numbers))
        for number, text in zip(p.line_numbers, texts):
            # The naive splitter joins words with single spaces.
            original = " ".join(file_lines[number - 1].split())
            assert text and " ".join(text.split()) in original


@every_file
def test_naive_splitter_keeps_every_word(name):
    lines = document(name).lines
    kept = {n for p in passages("naive", name) for n in p.line_numbers}
    assert kept == {n for n, text in enumerate(lines, 1) if text.strip()}


@every_file
def test_structured_splitter_drops_only_page_furniture(name):
    lines = document(name).lines
    words = Counter()
    for p in passages("structured", name):
        for number, text in zip(p.line_numbers, p.text.split("\n")):
            words[number] += len(text.split())
    for number, text in enumerate(lines, 1):
        if number in words:
            assert words[number] == len(text.split()), number  # Nothing cut off.
        elif text.strip():
            furniture = structured._FURNITURE.fullmatch(text)
            assert furniture or text.isdigit() or text == "(Unaudited)", (number, text)


@every_file
def test_structured_passages_never_cross_an_item(name):
    labels = documents.sections(document(name))
    for p in passages("structured", name):
        assert {labels[n - 1] for n in p.line_numbers} == {p.section}


# --- Sections ----------------------------------------------------------------


@pytest.mark.parametrize(
    "ticker, item, heading",
    [
        ("AAPL", "Item 1A", "Item 1A. Risk Factors"),
        ("AAPL", "Item 7", "Item 7. Management’s Discussion and Analysis"),
        ("COF", "Item 1A", "Item 1A. Risk Factors"),
        ("COF", "Item 7", "Item 7. Management’s Discussion and Analysis"),
        ("MU", "Item 1A", "ITEM 1A. RISK FACTORS"),
        ("MU", "Item 7", "ITEM 7. MANAGEMENT’S DISCUSSION AND ANALYSIS"),
        ("NVDA", "Item 1A", "Item 1A. Risk Factors"),
        ("NVDA", "Item 7", "Item 7. Management's Discussion and Analysis"),
    ],
)
def test_item_starts_at_its_heading_not_in_the_table_of_contents(ticker, item, heading):
    filing = document(f"{ticker}_2026_10-K")
    labels = documents.sections(filing)
    first = labels.index(item)
    assert filing.lines[first].startswith(heading)
    assert sum(label == item for label in labels) > 100


@pytest.mark.parametrize("ticker", ["AAPL", "COF", "MU", "NVDA"])
def test_10k_items_are_all_found_in_order(ticker):
    labels = documents.sections(document(f"{ticker}_2026_10-K"))
    found = [s for s in dict.fromkeys(labels) if "Statements" not in s]
    # Item 16 comes last, and every 10-K here has all of them.
    assert found == [documents.COVER] + [
        f"Item {n}"
        for n in "1 1A 1B 1C 2 3 4 5 6 7 7A 8 9 9A 9B 9C 10 11 12 13 14 15 16".split()
    ]


def test_nvda_statements_under_item_15_are_labelled():
    filing = document("NVDA_2026_10-K")
    labels = documents.sections(filing)
    [income] = [
        i
        for i, text in enumerate(filing.lines)
        if text == "Consolidated Statements of Income" and " Statements" in labels[i]
    ][:1]
    assert labels[income] == "Item 15 Financial Statements"
    exhibits = max(i for i, t in enumerate(filing.lines) if t.lower() == "exhibit index")
    assert labels[exhibits] == "Item 15"
    # The others have their statements in Item 8 and need no such label.
    for ticker in ("AAPL", "COF", "MU"):
        assert "Item 15 Financial Statements" not in documents.sections(
            document(f"{ticker}_2026_10-K")
        )


@pytest.mark.parametrize("name", [f for f in FILES if "10-Q" in f])
def test_10q_items_say_which_part(name):
    labels = set(documents.sections(document(name)))
    assert {"Part I Item 1", "Part I Item 2", "Part II Item 1", "Part II Item 6"} <= labels
    assert all(s.startswith("Part ") for s in labels - {documents.COVER})


@pytest.mark.parametrize("name", [f for f in FILES if "earnings-release" in f])
def test_releases_have_no_items(name):
    assert set(documents.sections(document(name))) == {"Earnings release"}


# --- Headings and tables -----------------------------------------------------


def test_cof_table_keeps_its_title_units_and_periods():
    [p] = containing("COF_10-Q_2026-09-30", 2345)
    assert "Total credit card | 2,745 | 4.01" in p.text
    assert "Table 25: Net Charge-Offs (Recoveries)" in p.text
    assert "Three Months Ended September 30, | Nine Months Ended" in p.text
    assert "(Dollars in millions) | Amount | Rate(1)" in p.text
    assert p.section == "Part I Item 2"
    assert p.subheading == "Table 25: Net Charge-Offs (Recoveries)"


def test_a_row_spread_over_two_lines_stays_together():
    [name], [values] = containing("MU_2026_10-K", 1688), containing("MU_2026_10-K", 1689)
    assert name is values
    assert "MCBU\n29,208 | 80 | %" in name.text


def test_a_long_table_repeats_its_headings_on_every_part():
    parts = [
        p
        for p in passages("structured", "COF_2026_10-K")
        if p.subheading == "Three-Year Summary of Selected Financial Data"
        and p.line_start < 2200
    ]
    assert len(parts) == 2
    columns = "(Dollars in millions, except per share data and as noted) | 2025 | 2024"
    assert columns in parts[0].text
    assert columns in parts[1].heading
    assert columns not in parts[1].text  # The file has it once, so it's marked as added.
    assert parts[0].line_end < parts[1].line_start
    # The label "Common share statistics" went with the rows it describes.
    assert parts[1].text.startswith("Common share statistics\nBasic earnings per")


def test_notes_listed_in_a_table_of_contents_are_not_headings():
    subheadings = {
        p.subheading for p in passages("structured", "COF_2026_10-K") if p.section == "Item 7"
    }
    assert not any("Subsequent Events" in s for s in subheadings)


@pytest.mark.parametrize("line, product", [(894, "iPhone"), (902, "iPad")])
def test_a_heading_may_start_with_a_small_letter(line, product):
    [p] = containing("AAPL_2026_10-K", line)
    assert p.text.startswith(f"{product}\n{product} net sales")
    assert p.subheading == product  # Not the heading before it.


def test_page_numbers_without_a_page_header_are_dropped():
    # NVDA's 10-Qs print only the number at the bottom of a page.
    assert document("NVDA_10-Q_2026-10-25").lines[2014] == "40"
    assert not containing("NVDA_10-Q_2026-10-25", 2015)


# --- Metadata ----------------------------------------------------------------


@pytest.mark.parametrize(
    "name, fiscal_year",
    [
        ("COF_2026_10-K", 2025),  # The file name has the year it was filed.
        ("COF_10-Q_2026-09-30", 2026),
        ("NVDA_2026_10-K", 2026),
        ("NVDA_10-Q_2026-04-26", 2027),  # NVDA's year ends in January.
        ("NVDA_earnings-release_2026-10-25", 2027),
        ("MU_earnings-release_2026-09-03", 2026),
    ],
)
def test_fiscal_year_is_the_companys_own(name, fiscal_year):
    assert document(name).source.fiscal_year == fiscal_year


@pytest.mark.parametrize(
    "name, line, citation",
    [
        ("NVDA_2026_10-K", 3622, "[10-K FY2026, Item 15 Financial Statements, l.3618-3641]"),
        ("COF_10-Q_2026-09-30", 2345, "[10-Q 2026-09-30, Part I Item 2, l.2327-2361]"),
    ],
)
def test_citation(name, line, citation):
    [p] = containing(name, line)
    assert p.citation == citation


def test_release_citation():
    first = passages("structured", "AAPL_earnings-release_2026-09-26")[1]
    assert first.citation.startswith("[release 2026-09-26, l.")


def test_token_counts_are_not_capped_at_the_models_limit():
    # The saved tokenizer truncates by default, which would hide a long passage.
    assert tokens.count("revenue " * 1000) == 1000
