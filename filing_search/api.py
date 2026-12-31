"""The search function."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from llama_index.core import VectorStoreIndex
from llama_index.core.base.embeddings.base import BaseEmbedding
from llama_index.core.vector_stores import MetadataFilter, MetadataFilters

from . import documents, index
from .models import Passage, Result
from .settings import INDEXES, SPLITTER, TOP_K


def search_filings(
    ticker: str,
    question: str,
    top_k: int = TOP_K,
    *,
    only_10k: bool = False,
    splitter: str = SPLITTER,
    model: BaseEmbedding | None = None,
    folder: Path = INDEXES,
) -> list[Result]:
    """The passages closest in meaning to a question, best first.

    There is always a closest passage, even when the filings hold no answer, so
    a result is something to read and check, not an answer. `only_10k` leaves
    out 10-Qs and earnings releases, to compare with the baselines.
    """
    ticker = ticker.upper()
    if ticker not in documents.tickers():
        raise ValueError(f"No filings for {ticker}. There are: {documents.tickers()}")
    if splitter not in index.SPLITTERS:
        raise ValueError(f"Unknown splitter {splitter!r}. Use {list(index.SPLITTERS)}")
    if not question.strip():
        raise ValueError("The question is empty.")

    filters = MetadataFilters(filters=[MetadataFilter(key="form", value="10-K")])
    if model:
        loaded = index.load(ticker, splitter, model, folder)
    else:
        loaded = _real(ticker, splitter, folder)
    retriever = loaded.as_retriever(
        similarity_top_k=top_k, filters=filters if only_10k else None
    )
    return [
        Result(
            passage=Passage.model_validate_json(hit.node.metadata["passage"]),
            score=hit.score,
        )
        for hit in retriever.retrieve(question)
    ]


@lru_cache(maxsize=16)
def _real(ticker: str, splitter: str, folder: Path) -> VectorStoreIndex:
    """Loading takes longer than searching, so it's done once per process."""
    return index.load(ticker, splitter, folder=folder)
