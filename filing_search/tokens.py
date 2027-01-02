"""Counts tokens the way the embedding model does."""

from functools import cache

from tokenizers import CompiledTokenizer, Tokenizer

from .settings import TOKENIZER

SPECIAL_TOKENS = 2
"""The model adds a start and an end marker to every text."""


@cache
def _tokenizer() -> CompiledTokenizer:
    return Tokenizer.from_file(str(TOKENIZER)).compile()


@cache
def count(text: str) -> int:
    """Tokens in `text`, without the two markers.

    The tokenizer never joins characters across a space or a line break, so
    counts of separate words or lines can be added up.
    """
    # Without truncation=None, a text over the limit could be counted as at it.
    return len(_tokenizer().encode(text, add_special_tokens=False, truncation=None))
