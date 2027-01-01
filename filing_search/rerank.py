"""Rereads the passages a search found, next to the question, and scores them.

The index compares a question with a summary of each passage made in advance. A
reranker reads both together, which is more exact but far slower, so it only
sees the best passages from the index. It can't bring back one that isn't there.
"""

from __future__ import annotations

import sys
from copy import copy
from functools import cache
from typing import Protocol

from .models import Passage
from .settings import MODEL_CACHE, RERANK_OVERLAP, RERANKERS

_WITHOUT = "To search without it, use reranker=None, or --reranker none."
_MEGABYTES = {RERANKERS["small"]: 90, RERANKERS["large"]: 570}


class RerankerNotReady(Exception):
    """The reranking model isn't on this computer and couldn't be downloaded."""



class Reranker(Protocol):
    def scores(self, question: str, passages: list[Passage]) -> list[float]: ...


class CrossEncoder:
    """A reranking model that runs on this computer, through FastEmbed."""

    def __init__(self, name: str) -> None:
        self._model = _load(name)
        tokenizer = self._model.model.tokenizer
        self.limit: int = tokenizer.truncation["max_length"]
        """Question and passage together. The model drops the rest in silence."""
        self._tokenizer = copy(tokenizer)
        self._tokenizer.no_truncation()
        self._tokenizer.no_padding()

    def scores(self, question: str, passages: list[Passage]) -> list[float]:
        """One score per passage: the best of its parts, if it has to be cut."""
        parts = [(i, t) for i, p in enumerate(passages) for t in self.parts(question, p)]
        best = [float("-inf")] * len(passages)
        for i, text in parts:
            # One at a time: the large model's rounding depends on what else is
            # in the batch, so a score would change with its neighbours. It also
            # takes no longer.
            [score] = self._model.rerank(question, [text])
            best[i] = max(best[i], score)
        return best

    def size(self, question: str, text: str) -> int:
        return len(self._tokenizer.encode((question, text)).ids)

    def parts(self, question: str, passage: Passage) -> list[str]:
        """The passage, or overlapping parts of it that fit beside the question.

        Each part starts with the passage's heading, so none loses its context.
        """
        if self.size(question, passage.embedded_text) <= self.limit:
            return [passage.embedded_text]
        room = self.limit - self.size(question, passage.heading)
        words = passage.text.split()
        sizes = [
            len(self._tokenizer.encode(w, add_special_tokens=False).ids) for w in words
        ]
        parts, start = [], 0
        while True:
            end, used = start, 0
            while end < len(words) and used + sizes[end] <= room:
                used += sizes[end]
                end += 1
            if end == start:  # Nothing fits beside such a long question.
                raise ValueError("The question is too long for the reranker.")
            parts.append(f"{passage.heading}\n{' '.join(words[start:end])}".strip())
            if end == len(words):
                return parts
            start = max(start + 1, end - int((end - start) * RERANK_OVERLAP))


def _load(name: str):
    """From the cache, or downloaded with a notice, since it takes a while."""
    from fastembed.rerank.cross_encoder import TextCrossEncoder
    from loguru import logger

    logger.disable("fastembed")  # It logs a missing model as an error.
    try:
        return TextCrossEncoder(name, cache_dir=str(MODEL_CACHE), local_files_only=True)
    except ValueError:
        print(
            f"Downloading the reranking model {name}, about {_MEGABYTES[name]} MB. "
            f"This happens once. {_WITHOUT}",
            file=sys.stderr,
        )
    finally:
        logger.enable("fastembed")
    try:
        return TextCrossEncoder(name, cache_dir=str(MODEL_CACHE))
    except Exception as error:
        raise RerankerNotReady(
            f"Couldn't download the reranking model {name}. {_WITHOUT}"
        ) from error


@cache
def cross_encoder(name: str) -> CrossEncoder:
    """Loading takes seconds, so it's done once per process."""
    return CrossEncoder(name)
