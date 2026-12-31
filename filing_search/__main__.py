"""Searches from the command line:

    python -m filing_search NVDA "What did networking revenue come to?"
"""

import argparse

from . import index
from .api import search_filings
from .settings import SPLITTER, TOP_K


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m filing_search")
    parser.add_argument("ticker")
    parser.add_argument("question")
    parser.add_argument("--top-k", type=int, default=TOP_K)
    parser.add_argument("--only-10k", action="store_true")
    parser.add_argument("--splitter", choices=index.SPLITTERS, default=SPLITTER)
    args = parser.parse_args()
    results = search_filings(
        args.ticker,
        args.question,
        args.top_k,
        only_10k=args.only_10k,
        splitter=args.splitter,
    )
    for result in results:
        p = result.passage
        print(f"\n{result.score:.3f}  {p.citation}  {p.source.file}")
        print(p.embedded_text)


if __name__ == "__main__":
    main()
