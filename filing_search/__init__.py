"""Finds passages in the saved filings that may answer a question.

    from filing_search import search_filings

    for result in search_filings("NVDA", "What was networking revenue?"):
        print(result.score, result.passage.citation, result.passage.text)

A filing is cut into passages, and every passage keeps its place: the filing,
the Item and the lines in the .txt file. There are two ways to cut, to compare:

- naive.py: a fixed number of words, ignoring the document's structure.
- structured.py: at Items, headings, paragraphs and tables.

Build the indexes first: python -m filing_search.build
See docs/design.md section 3.12 for the decisions behind it.
"""

from .api import search_filings
from .index import IndexNotReady
from .models import Passage, Result, Source
from .rerank import RerankerNotReady

__all__ = [
    "IndexNotReady",
    "Passage",
    "RerankerNotReady",
    "Result",
    "Source",
    "search_filings",
]
