"""The search function."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from llama_index.core import VectorStoreIndex
from llama_index.core.base.embeddings.base import BaseEmbedding
from llama_index.core.vector_stores import MetadataFilter, MetadataFilters

from . import documents, index
from .models import Passage, Result
from .rerank import Reranker, cross_encoder
from .rewrite import rewrite as add_filing_terms
from .settings import (
    INDEXES,
    RERANK_CANDIDATES,
    RERANKER,
    RERANKERS,
    REWRITE,
    SPLITTER,
    TOP_K,
)


def search_filings(
    ticker: str,
    question: str,
    top_k: int = TOP_K,
    *,
    only_10k: bool = False,
    splitter: str = SPLITTER,
    rewrite: bool = REWRITE,
    reranker: str | Reranker | None = RERANKER,
    model: BaseEmbedding | None = None,
    folder: Path = INDEXES,
) -> list[Result]:
    """The passages that fit a question best, best first.

    There is always a best passage, even when the filings hold no answer, so a
    result is something to read and check, not an answer. `only_10k` leaves out
    10-Qs and earnings releases, to compare with the baselines. `rewrite` adds
    filing terms to the question for the index, and `reranker` ("small", "large"
    or None) has a second model reorder the results. That model reads the
    question as it was asked. "large" takes about 5 seconds; None is instant.
    """
    ticker = ticker.upper()
    if ticker not in documents.tickers():
        raise ValueError(f"No filings for {ticker}. There are: {documents.tickers()}")
    if splitter not in index.SPLITTERS:
        raise ValueError(f"Unknown splitter {splitter!r}. Use {list(index.SPLITTERS)}")
    if isinstance(reranker, str) and reranker not in RERANKERS:
        raise ValueError(f"Unknown reranker {reranker!r}. Use {list(RERANKERS)}")
    if not question.strip():
        raise ValueError("The question is empty.")

    searched = add_filing_terms(question, ticker) if rewrite else question
    filters = MetadataFilters(filters=[MetadataFilter(key="form", value="10-K")])
    if model:
        loaded = index.load(ticker, splitter, model, folder)
    else:
        loaded = _real(ticker, splitter, folder)
    retriever = loaded.as_retriever(
        similarity_top_k=max(top_k, RERANK_CANDIDATES) if reranker else top_k,
        filters=filters if only_10k else None,
    )
    results = [
        Result(
            passage=Passage.model_validate_json(hit.node.metadata["passage"]),
            score=hit.score,
            searched=searched,
        )
        for hit in retriever.retrieve(searched)
    ]
    if reranker:
        if isinstance(reranker, str):
            reranker = cross_encoder(RERANKERS[reranker])
        results = _reorder(question, results, reranker)
    return results[:top_k]


def _reorder(question: str, results: list[Result], reranker: Reranker) -> list[Result]:
    scores = reranker.scores(question, [r.passage for r in results])
    rescored = [r.model_copy(update={"score": s}) for r, s in zip(results, scores)]
    return sorted(rescored, key=lambda r: r.score, reverse=True)


@lru_cache(maxsize=16)
def _real(ticker: str, splitter: str, folder: Path) -> VectorStoreIndex:
    """Loading takes longer than searching, so it's done once per process."""
    return index.load(ticker, splitter, folder=folder)
