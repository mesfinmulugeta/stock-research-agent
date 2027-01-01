"""Scores the search on three sets of questions, each on its own:

    python -m filing_search.score [--set original|holdout|mes] [--save FILE]

- original: evals/filing_questions.json. Its misses were analysed before question
  rewriting and reranking were added, so gains on it are weaker evidence.
- holdout: evals/filing_questions_holdout.json, written before both. It decides.
- mes: evals/filing_questions_mes.json, the project owner's questions, written
  without using the glossary. The fairest test, but a small one.

What counts as a hit was fixed before any result was seen. A passage is a hit
when it comes from the right filing and its own text, not the heading added in
front, holds the answer at a place the question cites (its main lines or one of
`also_at`):

- text: every full sentence line (10 words or more) of that place, uncut.
- table: a cited line with the answer's figure.

Some questions have several parts. Each part is tested on its own, by the rule
above. The question is a full hit at the rank where the results so far hold every
part, and a partial hit when they hold at least one. Parts the filings don't
answer are listed in the question and not scored.

A passage that only overlaps the cited lines is counted apart, as `touches`.
The strict rule is hard on long paragraphs, which a fixed-size cut often splits.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from . import index
from .api import search_filings
from .documents import tickers
from .models import Passage, Result
from .rerank import Reranker, cross_encoder
from .rewrite import rewrite
from .settings import (
    MODEL,
    NAIVE_OVERLAP,
    NAIVE_WORDS,
    RERANK_CANDIDATES,
    RERANK_OVERLAP,
    RERANKERS,
    ROOT,
)

QUESTIONS = ROOT / "evals" / "filing_questions.json"
HOLDOUT = ROOT / "evals" / "filing_questions_holdout.json"
MES = ROOT / "evals" / "filing_questions_mes.json"
SETS = {"original": QUESTIONS, "holdout": HOLDOUT, "mes": MES}
CUTOFFS = (1, 3, 5)
DEPTH = 50
"""Ranks are compared down to here. A reranker sees no more than this either."""
REACH = (20, 50, 100)
"""How often the answer is this high before reranking: the most it can rescue."""
SENTENCE_WORDS = 10


def parts_of(question: dict) -> list[dict]:
    """The question itself holds the first part; most have only that one."""
    return [question, *question.get("other_parts", [])]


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


def part_ranks(results: list[Result], question: dict, test) -> list[int | None]:
    return [rank(results, part, test) for part in parts_of(question)]


def full_rank(ranks: list[int | None]) -> int | None:
    """Where the last part turns up, or None if any part is missing."""
    return None if None in ranks else max(ranks)


def partial_rank(ranks: list[int | None]) -> int | None:
    """Where the first part turns up."""
    return min((r for r in ranks if r is not None), default=None)


# --- What is compared --------------------------------------------------------


class Remembering:
    """A reranker that scores each question and passage once.

    The same pairs come up in several variants. Scores don't depend on the other
    passages, so this changes the time and nothing else.
    """

    def __init__(self, name: str) -> None:
        self._model = cross_encoder(RERANKERS[name])
        self._known: dict[tuple[str, str], float] = {}

    def scores(self, question: str, passages: list[Passage]) -> list[float]:
        keys = [(question, p.embedded_text) for p in passages]
        new = {k: p for k, p in zip(keys, passages) if k not in self._known}
        scores = self._model.scores(question, list(new.values()))
        self._known.update(zip(new, scores))
        return [self._known[k] for k in keys]


class ReadingAddedTerms:
    """Side note: a reranker that reads the question with the added terms."""

    def __init__(self, reranker: Reranker) -> None:
        self._reranker = reranker

    def scores(self, question: str, passages: list[Passage]) -> list[float]:
        expanded = rewrite(question, passages[0].source.ticker)
        return self._reranker.scores(expanded, passages)


@dataclass(frozen=True)
class Variant:
    name: str
    splitter: str
    rewrite: bool = False
    reranker: str | None = None
    reads_added_terms: bool = False

    @property
    def baseline(self) -> str:
        return self.splitter


VARIANTS = [
    *(
        Variant(f"{splitter}{label}", splitter, rewriting, reranker)
        for splitter in ("structured", "naive")
        for label, rewriting, reranker in (
            ("", False, None),
            (" + rewrite", True, None),
            (" + small", False, "small"),
            (" + large", False, "large"),
            (" + rewrite + small", True, "small"),
            (" + rewrite + large", True, "large"),
        )
    ),
    Variant("structured-no-label", "structured-no-label"),
    Variant("structured + rewrite + small*", "structured", True, "small", True),
    Variant("structured + rewrite + large*", "structured", True, "large", True),
]


def score(
    variant: Variant,
    questions: list[dict],
    rerankers: dict[str, Reranker],
    *,
    only_10k: bool = False,
) -> list[dict]:
    """One row per question."""
    reranker = rerankers[variant.reranker] if variant.reranker else None
    if variant.reads_added_terms:
        reranker = ReadingAddedTerms(reranker)
    rows = []
    for q in questions:
        results = search_filings(
            q["ticker"],
            q["question"],
            RERANK_CANDIDATES if reranker else max(REACH),
            only_10k=only_10k,
            splitter=variant.splitter,
            rewrite=variant.rewrite,
            reranker=reranker,
        )
        row = {
            "id": q["id"],
            "type": q["type"],
            "form": q["form"],
            "searched": results[0].searched,
            "top_score": round(results[0].score, 3),
            "top_5": [
                {"citation": r.passage.citation, "score": round(r.score, 3)}
                for r in results[:5]
            ],
        }
        if q["answerable"]:
            ranks = part_ranks(results, q, is_hit)
            row["rank"] = full_rank(ranks)
            row["touch_rank"] = full_rank(part_ranks(results, q, touches))
            if len(ranks) > 1:
                row["part_ranks"] = {
                    p["part"]: r for p, r in zip(parts_of(q), ranks)
                }
            row["partial_rank"] = partial_rank(ranks)
        rows.append(row)
    return rows


def seconds_per_search(variant: Variant, questions: list[dict]) -> float:
    """Measured on one question per company, with everything already loaded."""
    sample = list({q["ticker"]: q for q in questions}.values())

    def search_all() -> None:
        for q in sample:
            search_filings(
                q["ticker"],
                q["question"],
                splitter=variant.splitter,
                rewrite=variant.rewrite,
                reranker=variant.reranker,
            )

    if not variant.reranker:  # Loads the indexes. Later variants find them ready.
        search_all()
    start = time.perf_counter()
    search_all()
    return (time.perf_counter() - start) / len(sample)


# --- Reporting ---------------------------------------------------------------


def hits(rows: list[dict], cutoff: int, key: str = "rank") -> int:
    return sum(r[key] is not None and r[key] <= cutoff for r in rows)


def within_depth(row: dict) -> int | None:
    return row["rank"] if row["rank"] and row["rank"] <= DEPTH else None


def moved(rows: list[dict], before: list[dict]) -> tuple[list[str], list[str]]:
    """Which answers rank higher than before, and which lower or not at all."""
    better, worse = [], []
    for old, new in zip(before, rows):
        was, now = within_depth(old), within_depth(new)
        if (now or DEPTH + 1) != (was or DEPTH + 1):
            group = better if (now or DEPTH + 1) < (was or DEPTH + 1) else worse
            group.append(f"{new['id']} {was or '–'}→{now or '–'}")
    return better, worse


def table(header: list[str], rows: list[list]) -> str:
    lines = [header, ["---"] * len(header), *rows]
    return "\n".join(f"| {' | '.join(map(str, line))} |" for line in lines)


def _summary(name: str, rows: list[dict]) -> list[str]:
    text = [r for r in rows if r["type"] == "text"]
    tables = [r for r in rows if r["type"] == "table"]
    return [
        name,
        *(f"{hits(rows, k)}/{len(rows)}" for k in CUTOFFS),
        f"{hits(text, 5)}/{len(text)}",
        f"{hits(tables, 5)}/{len(tables)}",
        f"{hits(rows, 5, 'touch_rank')}/{len(rows)}",
    ]


def report(title: str, results: dict) -> str:
    full, annual, none = (
        results[k] for k in ("all_filings", "only_10k", "unanswerable")
    )
    head = ["Top 1", "Top 3", "**Top 5**", "Text, top 5", "Tables, top 5", "Touches, top 5"]
    parts = [
        f"## {title}: all filings",
        table(["Variant", *head], [_summary(n, rows) for n, rows in full.items()]),
        f"## {title}: 10-K questions, 10-Ks only",
        table(["Variant", *head], [_summary(n, rows) for n, rows in annual.items()]),
        f"## {title}: how high the answer is before reranking",
        table(
            ["Variant", *(f"Top {k}" for k in REACH)],
            [
                [v.name, *(f"{hits(full[v.name], k)}/{len(full[v.name])}" for k in REACH)]
                for v in VARIANTS
                if not v.reranker and v.name in full
            ],
        ),
        f"## {title}: rank of the first hit (– means not in the top {DEPTH})",
    ]
    shown = [v.name for v in VARIANTS if v.splitter == "structured" and not v.reads_added_terms]
    shown.insert(0, "naive")
    rows = [
        [row["id"], row["type"], *(within_depth(full[n][i]) or "–" for n in shown)]
        for i, row in enumerate(full[shown[0]])
    ]
    parts.append(table(["Question", "Type", *shown], rows))
    if any("part_ranks" in row for row in full[shown[0]]):
        parts += _parts_report(title, full, annual, shown)
    parts.append(f"## {title}: answers that moved")
    changes = []
    for v in VARIANTS:
        if v.name != v.baseline:
            better, worse = moved(full[v.name], full[v.baseline])
            changes.append([v.name, len(better), len(worse), ", ".join(worse) or "none"])
    parts.append(table(["Variant", "Better", "Worse", "Which got worse"], changes))
    if any(none.values()):
        parts.append(f"## {title}: top score with and without an answer in the filings")
        scores = [
            [
                name,
                f"{min(r['top_score'] for r in full[name]):.2f}"
                f" to {max(r['top_score'] for r in full[name]):.2f}",
                *(f"{r['top_score']:.2f}" for r in rows),
            ]
            for name, rows in none.items()
        ]
        ids = [r["id"] for r in next(iter(none.values()))]
        parts.append(table(["Variant", "Answerable", *ids], scores))
    return "\n\n".join(parts)


def _parts_report(title: str, full: dict, annual: dict, shown: list[str]) -> list[str]:
    """For questions with several parts: which parts were found, and where."""
    counts = [
        [
            name,
            *(
                f"{hits(rows, 5, key)}/{len(rows)}"
                for rows in (full[name], annual[name])
                for key in ("rank", "partial_rank")
            ),
        ]
        for name in full
    ]
    by_part = [
        [row["id"], part, *(full[n][i]["part_ranks"][part] or "–" for n in shown)]
        for i, row in enumerate(full[shown[0]])
        for part in row.get("part_ranks", {})
    ]
    searched = [[r["id"], r["searched"]] for r in full["structured + rewrite"]]
    return [
        f"## {title}: full and partial hits in the top 5",
        table(["Variant", "Full", "At least one part", "Full, 10-Ks", "Part, 10-Ks"], counts),
        f"## {title}: rank of each part",
        table(["Question", "Part", *shown], by_part),
        f"## {title}: what rewriting searched for",
        table(["Question", "Searched"], searched),
    ]


def in_10k(question: dict) -> bool:
    return all(part["form"] == "10-K" for part in parts_of(question))


def run(questions: list[dict], rerankers: dict[str, Reranker], note: Callable) -> dict:
    groups = {
        "all_filings": ([q for q in questions if q["answerable"]], False),
        "only_10k": ([q for q in questions if q["answerable"] and in_10k(q)], True),
        "unanswerable": ([q for q in questions if not q["answerable"]], False),
    }
    results = {}
    for group, (selected, only_10k) in groups.items():
        results[group] = {}
        for v in VARIANTS:
            results[group][v.name] = score(v, selected, rerankers, only_10k=only_10k)
            note(f"{group}: {v.name}")
    return results


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m filing_search.score")
    parser.add_argument("--set", choices=SETS, help="score only this set")
    parser.add_argument("--save", type=Path, help="also write every detail as JSON")
    args = parser.parse_args()

    start = time.monotonic()

    def note(text: str) -> None:
        print(f"{time.monotonic() - start:5.0f} s  {text}", file=sys.stderr, flush=True)

    original = json.loads(QUESTIONS.read_text())
    seconds = {
        v.name: round(seconds_per_search(v, original), 2)
        for v in VARIANTS
        if v.splitter == "structured" and not v.reads_added_terms
    }
    note("timing")
    rerankers = {name: Remembering(name) for name in RERANKERS}
    chosen = [args.set] if args.set else list(SETS)
    results = {}
    for name in chosen:
        results[name] = run(json.loads(SETS[name].read_text()), rerankers, note)
        print(report(name.capitalize(), results[name]), end="\n\n")
    print("## Seconds per search\n")
    print(table(["Variant", "Seconds"], [[n, f"{s:.2f}"] for n, s in seconds.items()]))
    print("\n\\* The reranker reads the added terms too. A side note, not a candidate.")

    if args.save:
        settings = {
            "model": MODEL,
            "naive_words": NAIVE_WORDS,
            "naive_overlap": NAIVE_OVERLAP,
            "rerankers": RERANKERS,
            "rerank_candidates": RERANK_CANDIDATES,
            "rerank_overlap": RERANK_OVERLAP,
            "passages": {
                s: {t: len(index.passages(t, s)) for t in tickers()} for s in index.SPLITTERS
            },
        }
        record = {"settings": settings, "seconds_per_search": seconds, **results}
        args.save.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
