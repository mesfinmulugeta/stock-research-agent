"""What counts as a hit, checked on made-up passages. No search results here."""

import json

import pytest

from filing_search import Result, index, score

QUESTIONS = json.loads(score.QUESTIONS.read_text())
ANSWERABLE = [q for q in QUESTIONS if q["answerable"]]


def question(id):
    return next(q for q in QUESTIONS if q["id"] == id)


def passage_with(q, splitter="structured"):
    """The passage that holds the main cited lines."""
    return next(p for p in index.passages(q["ticker"], splitter) if score.is_hit(p, q))


def change(passage, **update):
    return passage.model_copy(update=update)


CUT_BY_NAIVE = {"aapl-google-search", "nvda-china-h200", "nvda-ai-cloud-backstop"}
"""Paragraphs of 200-250 words that no 300-word window happens to hold whole. The
naive splitter can't get a hit on these, however good the search is."""


@pytest.mark.parametrize("splitter", index.SPLITTERS)
@pytest.mark.parametrize("q", ANSWERABLE, ids=lambda q: q["id"])
def test_which_answers_can_be_hit_at_all(q, splitter):
    found = index.passages(q["ticker"], splitter)
    cut = splitter == "naive" and q["id"] in CUT_BY_NAIVE
    assert any(score.is_hit(p, q) for p in found) != cut
    assert any(score.touches(p, q) for p in found)


def test_text_needs_the_whole_paragraph():
    q = question("aapl-google-search")
    whole = passage_with(q)
    at = whole.line_numbers.index(q["line_start"])
    lines = whole.text.split("\n")
    lines[at] = " ".join(lines[at].split()[:-1])  # One word short.
    cut = change(whole, text="\n".join(lines))
    assert not score.is_hit(cut, q)
    assert score.touches(cut, q)


def test_table_needs_the_figure_not_just_a_heading():
    q = question("nvda-networking")
    whole = passage_with(q)
    assert score.figure_of(q) == "31,376"
    without = change(whole, text=whole.text.replace("31,376", "x"))
    assert not score.is_hit(without, q)
    in_heading = change(without, heading=f"{whole.heading}\nNetworking | 31,376")
    assert not score.is_hit(in_heading, q)
    longer_number = change(whole, text=whole.text.replace("31,376", "131,376"))
    assert not score.is_hit(longer_number, q)


def test_the_right_words_in_the_wrong_filing_do_not_count():
    q = question("nvda-networking")
    whole = passage_with(q)
    source = whole.source.model_copy(update={"file": "data/filings/NVDA/other.txt"})
    assert not score.is_hit(change(whole, source=source), q)
    assert not score.touches(change(whole, source=source), q)


def test_another_place_with_the_same_answer_counts():
    q = question("cof-integration-cost")
    second = q["also_at"][0]
    hit = next(
        p
        for p in index.passages("COF", "structured")
        if second["line_start"] in p.line_numbers and p.source.file == second["file"]
    )
    assert q["line_start"] not in hit.line_numbers
    assert score.is_hit(hit, q)


def test_hits_counts_ranks_up_to_the_cutoff():
    rows = [{"rank": 1}, {"rank": 5}, {"rank": 6}, {"rank": None}]
    assert [score.hits(rows, k) for k in score.CUTOFFS] == [1, 1, 2]


# --- Questions with several parts --------------------------------------------

MES = {q["id"]: q for q in json.loads(score.MES.read_text())}


def test_a_full_hit_needs_every_part():
    assert score.full_rank([4, 2, 3]) == 4
    assert score.full_rank([1, None]) is None
    assert score.partial_rank([4, None, 2]) == 2
    assert score.partial_rank([None, None]) is None


def test_parts_may_come_from_different_passages():
    q = MES["mes-aapl-greater-china"]
    this_year, year_before = score.parts_of(q)
    found = index.passages("AAPL", "structured")
    only = [
        next(p for p in found if score.is_hit(p, one) and not score.is_hit(p, other))
        for one, other in ((this_year, year_before), (year_before, this_year))
    ]
    passages = [only[0], found[0], only[1]]
    results = [Result(passage=p, score=0, searched="") for p in passages]
    ranks = score.part_ranks(results, q, score.is_hit)
    assert ranks == [1, 3]
    assert score.full_rank(ranks) == 3


@pytest.mark.parametrize("splitter", index.SPLITTERS)
@pytest.mark.parametrize("q", MES.values(), ids=lambda q: q["id"])
def test_every_part_can_be_hit(q, splitter):
    if q["answerable"]:
        found = index.passages(q["ticker"], splitter)
        for part in score.parts_of(q):
            assert any(score.is_hit(p, part) for p in found), part["part"]
