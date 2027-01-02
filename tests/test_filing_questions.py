"""Every question in evals/filing_questions*.json must point at real text.

The answers were checked by hand. These tests catch a citation that no longer
matches its file, not a wrong reading of the passage.
"""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
QUESTIONS = [
    q
    for name in (
        "filing_questions.json",
        "filing_questions_holdout.json",
        "filing_questions_mes.json",
    )
    for q in json.loads((ROOT / "evals" / name).read_text())
]
# Each part of a question is checked like a question of its own.
ANSWERABLE = [
    {**part, "ticker": q["ticker"], "id": f"{q['id']}{f'-{i}' if i else ''}"}
    for q in QUESTIONS
    if q["answerable"]
    for i, part in enumerate([q, *q.get("other_parts", [])])
]
FIELDS = {
    "id", "ticker", "question", "type", "form", "accession", "file", "section",
    "line_start", "line_end", "answer", "answerable",
}  # fmt: skip


def by_id(questions):
    return pytest.mark.parametrize("q", questions, ids=lambda q: q["id"])


def places(q):
    """The main location, then any other that gives the same answer."""
    return [q, *q.get("also_at", [])]


def cited_text(place):
    lines = (ROOT / place["file"]).read_text(encoding="utf-8").split("\n")
    assert 1 <= place["line_start"] <= place["line_end"] <= len(lines)
    return "\n".join(lines[place["line_start"] - 1 : place["line_end"]])


def test_ids_are_unique():
    assert len({q["id"] for q in QUESTIONS}) == len(QUESTIONS)


@by_id(QUESTIONS)
def test_has_every_field(q):
    assert FIELDS <= q.keys()
    assert q["type"] in ("text", "table")


@by_id(ANSWERABLE)
def test_cited_lines_exist(q):
    for place in places(q):
        assert place["file"].startswith(f"data/filings/{q['ticker']}/")
        assert cited_text(place).strip()


@by_id(ANSWERABLE)
def test_form_and_accession_match_the_filing(q):
    metadata = json.loads((ROOT / q["file"]).with_suffix(".json").read_text())
    assert (q["form"], q["accession"]) == (metadata["form"], metadata["accession"])


@by_id([q for q in ANSWERABLE if q["type"] == "table"])
def test_table_figure_is_in_every_cited_range(q):
    # By convention, a table answer starts with the figure asked for.
    figure = re.search(r"\d[\d,]*(\.\d+)?", q["answer"]).group()
    for place in places(q):
        assert re.search(rf"(?<![\d.,]){re.escape(figure)}(?![\d,])", cited_text(place))


@by_id([q for q in QUESTIONS if "not_in_filings" in q])
def test_a_partly_answerable_question_records_the_search(q):
    assert q["not_in_filings"] and q["search_terms"]


@by_id([q for q in QUESTIONS if not q["answerable"]])
def test_unanswerable_questions_cite_nothing_and_record_the_search(q):
    assert q["file"] is q["accession"] is q["line_start"] is q["line_end"] is None
    assert q["search_terms"]
