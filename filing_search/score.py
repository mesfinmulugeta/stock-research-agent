"""Scores the splitters on evals/filing_questions.json:

    python -m filing_search.score [--save FILE]

What counts as a hit was fixed before any result was seen. A passage is a hit
when it comes from the right filing and its own text, not the heading added in
front, holds the answer at a place the question cites (its main lines or one of
`also_at`):

- text: every full sentence line (10 words or more) of that place, uncut.
- table: a cited line with the answer's figure.

A passage that only overlaps the cited lines is counted apart, as `touches`.
The strict rule is hard on long paragraphs, which a fixed-size cut often splits.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from . import index
from .api import search_filings
from .documents import tickers
from .models import Passage, Result
from .settings import MODEL, NAIVE_OVERLAP, NAIVE_WORDS, ROOT

QUESTIONS = ROOT / "evals" / "filing_questions.json"
CUTOFFS = (1, 3, 5)
DEPTH = 50
"""How far down to look for a missed answer, to tell a near miss from a far one."""
SENTENCE_WORDS = 10


def places(question: dict) -> list[dict]:
    """The main place, then any other that gives the same answer."""
    return [question, *question.get("also_at", [])]


def is_hit(passage: Passage, question: dict) -> bool:
    found = _table_hit if question["type"] == "table" else _text_hit
    return any(
        passage.source.file == place["file"] and found(passage, place, question)
        for place in places(question)
    )


def touches(passage: Passage, question: dict) -> bool:
    return any(
        passage.source.file == place["file"]
        and any(place["line_start"] <= n <= place["line_end"] for n in passage.line_numbers)
        for place in places(question)
    )


def _text_hit(passage: Passage, place: dict, question: dict) -> bool:
    lines = (ROOT / place["file"]).read_text(encoding="utf-8").split("\n")
    needed = {
        n: lines[n - 1].split()
        for n in range(place["line_start"], place["line_end"] + 1)
        if len(lines[n - 1].split()) >= SENTENCE_WORDS
    }
    held = {n: text.split() for n, text in _numbered(passage)}
    return all(held.get(n) == words for n, words in needed.items())


def _table_hit(passage: Passage, place: dict, question: dict) -> bool:
    figure = figure_of(question)
    whole = re.compile(rf"(?<![\d.,]){re.escape(figure)}(?![\d]|[.,]\d)")
    return any(
        place["line_start"] <= n <= place["line_end"] and whole.search(text)
        for n, text in _numbered(passage)
    )


def figure_of(question: dict) -> str:
    """By convention, a table answer starts with the figure asked for."""
    return re.search(r"\d[\d,]*(\.\d+)?", question["answer"]).group()


def _numbered(passage: Passage) -> list[tuple[int, str]]:
    return list(zip(passage.line_numbers, passage.text.split("\n")))


def rank(results: list[Result], question: dict, test) -> int | None:
    """The position of the first passage that passes, counted from 1."""
    ranks = (i for i, r in enumerate(results, 1) if test(r.passage, question))
    return next(ranks, None)


def score(splitter: str, questions: list[dict], *, only_10k: bool = False) -> list[dict]:
    """One row per question."""
    rows = []
    for q in questions:
        results = search_filings(
            q["ticker"], q["question"], DEPTH, only_10k=only_10k, splitter=splitter
        )
        row = {
            "id": q["id"],
            "type": q["type"],
            "form": q["form"],
            "top_score": round(results[0].score, 3),
            "top_5": [
                {"citation": r.passage.citation, "score": round(r.score, 3)}
                for r in results[:5]
            ],
        }
        if q["answerable"]:
            row["rank"] = rank(results, q, is_hit)
            row["touch_rank"] = rank(results, q, touches)
        rows.append(row)
    return rows


def hits(rows: list[dict], cutoff: int, key: str = "rank") -> int:
    return sum(r[key] is not None and r[key] <= cutoff for r in rows)


def _summary(title: str, rows: list[dict]) -> str:
    text = [r for r in rows if r["type"] == "text"]
    table = [r for r in rows if r["type"] == "table"]
    cells = [
        *(f"{hits(rows, k)}/{len(rows)}" for k in CUTOFFS),
        f"{hits(text, 5)}/{len(text)}",
        f"{hits(table, 5)}/{len(table)}",
        f"{hits(rows, 5, 'touch_rank')}/{len(rows)}",
    ]
    return " | ".join([f"| {title}", *cells]) + " |"


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m filing_search.score")
    parser.add_argument("--save", type=Path, help="also write every detail as JSON")
    save = parser.parse_args().save

    questions = json.loads(QUESTIONS.read_text())
    answerable = [q for q in questions if q["answerable"]]
    annual = [q for q in answerable if q["form"] == "10-K"]
    unanswerable = [q for q in questions if not q["answerable"]]
    full = {s: score(s, answerable) for s in index.SPLITTERS}
    limited = {s: score(s, annual, only_10k=True) for s in index.SPLITTERS}
    none = {s: score(s, unanswerable) for s in index.SPLITTERS}

    head = "Top 1 | Top 3 | **Top 5** | Text, top 5 | Tables, top 5 | Touches, top 5 |"
    for title, group in (
        ("All filings", full),
        ("10-K questions, 10-Ks only", limited),
    ):
        print(f"\n| {title} | {head}\n|{'---|' * 7}")
        for splitter, rows in group.items():
            print(_summary(splitter, rows))

    names = " | ".join(index.SPLITTERS)
    print(f"\nRank of the first hit (– means not in the top {DEPTH}); 10-K-only in brackets")
    print(f"\n| Question | Type | {names} |\n|{'---|' * (2 + len(full))}")
    for i, q in enumerate(answerable):
        cells = []
        for s in index.SPLITTERS:
            alone = [r["rank"] or "–" for r in limited[s] if r["id"] == q["id"]]
            cells.append(f"{full[s][i]['rank'] or '–'}" + "".join(f" ({r})" for r in alone))
        print(f"| {q['id']} | {q['type']} | {' | '.join(cells)} |")

    print(f"\nTop score where the filings have no answer\n\n| Question | {names} |")
    print("|---" * (1 + len(none)) + "|")
    for i, q in enumerate(unanswerable):
        cells = [f"{rows[i]['top_score']:.3f}" for rows in none.values()]
        print(f"| {q['id']} | {' | '.join(cells)} |")

    if save:
        settings = {
            "model": MODEL,
            "naive_words": NAIVE_WORDS,
            "naive_overlap": NAIVE_OVERLAP,
            "passages": {
                s: {t: len(index.passages(t, s)) for t in tickers()} for s in index.SPLITTERS
            },
        }
        record = {
            "settings": settings,
            "all_filings": full,
            "only_10k": limited,
            "unanswerable": none,
        }
        save.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
