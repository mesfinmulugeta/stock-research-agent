"""Builds, saves and loads the search indexes: one per company and splitter.

An index holds each passage with its embedding, a list of numbers that places
similar meanings close together. LlamaIndex stores and compares them.
"""

from __future__ import annotations

import hashlib
from functools import cache
from pathlib import Path

from llama_index.core import (
    Settings,
    StorageContext,
    VectorStoreIndex,
    load_index_from_storage,
)
from llama_index.core.base.embeddings.base import BaseEmbedding
from llama_index.core.llms import MockLLM
from llama_index.core.schema import TextNode

from . import documents, naive, structured
from .models import Passage
from .settings import INDEXES, MODEL, MODEL_CACHE

# LlamaIndex reaches for a paid LLM by default. Searching needs none, and this
# stand-in makes sure none is called.
Settings.llm = MockLLM()

SPLITTERS = {
    "naive": naive.split,
    "structured": structured.split,
    "structured-no-label": structured.split_without_label,
}

_FINGERPRINT = "fingerprint.txt"


class IndexNotReady(Exception):
    """There is no saved index, or it no longer matches the filings or code."""


@cache
def embedding_model() -> BaseEmbedding:
    """The real model. The first call ever downloads it (67 MB)."""
    from llama_index.embeddings.fastembed import FastEmbedEmbedding

    return FastEmbedEmbedding(
        model_name=MODEL, cache_dir=str(MODEL_CACHE), embed_batch_size=64
    )


def passages(ticker: str, splitter: str) -> list[Passage]:
    """Every passage of a company's filings."""
    return [p for d in documents.load(ticker) for p in SPLITTERS[splitter](d)]


def build(
    ticker: str,
    splitter: str,
    model: BaseEmbedding | None = None,
    folder: Path = INDEXES,
) -> int:
    """Embed a company's passages and save the index. Returns how many."""
    found = passages(ticker, splitter)
    # A batch takes as long as its longest text, so similar lengths go together.
    by_length = sorted(found, key=lambda p: p.token_count)
    index = VectorStoreIndex(
        [_node(p) for p in by_length], embed_model=model or embedding_model()
    )
    target = folder / splitter / ticker
    index.storage_context.persist(str(target))
    # Written last, so an interrupted build doesn't look finished.
    (target / _FINGERPRINT).write_text(_fingerprint(found))
    return len(found)


def load(
    ticker: str,
    splitter: str,
    model: BaseEmbedding | None = None,
    folder: Path = INDEXES,
) -> VectorStoreIndex:
    """A saved index, if it still matches what the filings and code give now."""
    target = folder / splitter / ticker
    saved = target / _FINGERPRINT
    if not saved.exists():
        raise IndexNotReady(f"No {splitter} index for {ticker}. {_REBUILD}")
    if saved.read_text() != _fingerprint(passages(ticker, splitter)):
        raise IndexNotReady(f"The {splitter} index for {ticker} is out of date. {_REBUILD}")
    storage = StorageContext.from_defaults(persist_dir=str(target))
    return load_index_from_storage(storage, embed_model=model or embedding_model())


_REBUILD = "Run: python -m filing_search.build"


def _node(passage: Passage) -> TextNode:
    metadata = {"form": passage.source.form, "passage": passage.model_dump_json()}
    return TextNode(
        text=passage.embedded_text,
        metadata=metadata,
        # LlamaIndex would otherwise add these to the text the model reads, and
        # push it past the limit.
        excluded_embed_metadata_keys=list(metadata),
    )


def _fingerprint(found: list[Passage]) -> str:
    digest = hashlib.sha256(MODEL.encode())
    for p in found:
        digest.update(p.model_dump_json().encode())
    return digest.hexdigest()
