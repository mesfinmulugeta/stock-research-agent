"""A company with more than one 10-K, which data/ doesn't have yet.

The filings are made up and live in a temporary folder. The two 10-Ks say almost
the same, as real ones do from year to year.
"""

import json

import pytest

from filing_search import IndexNotReady, documents, index, score, search_filings
from filing_search.rewrite import abbreviations
from tests.test_filing_search_index import WordEmbedding

TICKER = "ACME"
REVENUE = "Revenue from anvils grew because builders ordered many more of them this year."


def add(folder, name, form, period_end, filed, accession):
    company = folder / "data" / "filings" / TICKER
    company.mkdir(parents=True, exist_ok=True)
    metadata = {
        "ticker": TICKER,
        "form": form,
        "period_end": period_end,
        "filed": filed,
        "accession": accession,
    }
    (company / f"{name}.json").write_text(json.dumps(metadata))
    (company / f"{name}.txt").write_text(f"Item 7. Results\n\n{REVENUE}\n")


def add_10k(folder, year, period_end=None, accession=None):
    """Its year ends in January, like NVDA's, and it is filed in February."""
    name = f"{TICKER}_{year}_10-K"
    period_end, accession = period_end or f"{year}-01-25", accession or f"1-{year}"
    add(folder, name, "10-K", period_end, f"{year}-02-25", accession)


def add_10q(folder, period_end, accession):
    name = f"{TICKER}_10-Q_{period_end}"
    add(folder, name, "10-Q", period_end, period_end, accession)


@pytest.fixture
def folder(tmp_path, monkeypatch):
    monkeypatch.setattr(documents, "ROOT", tmp_path)
    monkeypatch.setattr(documents, "FILINGS", tmp_path / "data" / "filings")
    monkeypatch.setattr(score, "ROOT", tmp_path)
    abbreviations.cache_clear()
    yield tmp_path
    abbreviations.cache_clear()


def build(folder):
    """Arguments for a search of fake indexes, without the real reranker."""
    fake = {"model": WordEmbedding(), "folder": folder / "indexes"}
    for splitter in index.SPLITTERS:
        index.build(TICKER, splitter, **fake)
    return {**fake, "reranker": None}


@pytest.mark.parametrize("splitter", index.SPLITTERS)
def test_every_10k_is_searched_and_cited_by_its_year(folder, splitter):
    add_10k(folder, 2026)
    add_10k(folder, 2027)
    found = search_filings(TICKER, REVENUE, splitter=splitter, **build(folder))
    assert {(r.passage.source.accession, r.passage.source.fiscal_year) for r in found} == {
        ("1-2026", 2026),
        ("1-2027", 2027),
    }
    for r in found:
        assert f"[10-K FY{r.passage.source.fiscal_year}, Item 7, " in r.passage.citation


def test_only_10k_keeps_every_10k_and_nothing_else(folder):
    add_10k(folder, 2026)
    add_10q(folder, "2026-04-26", "2-1")
    add(folder, "release", "8-K EX-99.1", "2026-04-26", "2026-05-20", "2-2")
    add_10k(folder, 2027)
    fake = build(folder)
    assert len({r.passage.source.form for r in search_filings(TICKER, REVENUE, **fake)}) == 3
    limited = search_filings(TICKER, REVENUE, only_10k=True, **fake)
    assert {r.passage.source.accession for r in limited} == {"1-2026", "1-2027"}


@pytest.mark.parametrize(
    "years", [(2025,), (2026,), (2027,), (2025, 2026), (2026, 2027), (2025, 2027)]
)
def test_a_quarter_keeps_its_year_whichever_10ks_are_there(folder, years):
    for year in years:
        add_10k(folder, year)
    add_10q(folder, "2026-04-26", "2-1")
    add_10q(folder, "2026-10-25", "2-2")
    loaded = [d.source for d in documents.load(TICKER)]
    assert {s.fiscal_year for s in loaded if s.form == "10-Q"} == {2027}
    assert [s.fiscal_year for s in loaded if s.form == "10-K"] == list(years)


def test_a_new_10k_makes_the_index_out_of_date(folder):
    add_10k(folder, 2026)
    fake = build(folder)
    add_10k(folder, 2027)
    with pytest.raises(IndexNotReady, match="out of date"):
        search_filings(TICKER, REVENUE, **fake)


def test_a_question_matches_only_the_10k_it_cites(folder):
    add_10k(folder, 2026)
    add_10k(folder, 2027)
    file = f"data/filings/{TICKER}/{TICKER}_2026_10-K.txt"
    question = {"type": "text", "file": file, "line_start": 3, "line_end": 3}
    hits = [p for p in index.passages(TICKER, "structured") if score.is_hit(p, question)]
    assert [p.source.accession for p in hits] == ["1-2026"]


# --- Files that can't be right -----------------------------------------------


def test_the_same_filing_twice_is_refused(folder):
    add_10k(folder, 2026)
    add_10k(folder, 2027, accession="1-2026")
    with pytest.raises(ValueError, match=r"1-2026.*ACME_2026_10-K.*ACME_2027_10-K"):
        documents.load(TICKER)


def test_two_10ks_for_one_year_are_refused(folder):
    add_10k(folder, 2026)
    add_10k(folder, 2027, period_end="2026-01-25")
    with pytest.raises(ValueError, match=r"FY2026.*ACME_2026_10-K.*ACME_2027_10-K"):
        documents.load(TICKER)


def test_no_10k_is_explained(folder):
    add_10q(folder, "2026-04-26", "2-1")
    with pytest.raises(ValueError, match="No 10-K for ACME"):
        documents.load(TICKER)


@pytest.mark.parametrize("bad", ['{"form": "10-K"}', "not json", "[]"])
def test_bad_metadata_names_the_file(folder, bad):
    add_10k(folder, 2026)
    path = folder / "data" / "filings" / TICKER / "broken.json"
    path.write_text(bad)
    with pytest.raises(ValueError, match="broken.json"):
        documents.load(TICKER)
