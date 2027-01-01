"""Searches from the command line:

    python -m filing_search NVDA "What did networking revenue come to?"
"""

import argparse

from . import index
from .api import search_filings
from .rerank import RerankerNotReady
from .settings import RERANKER, RERANKERS, REWRITE, SPLITTER, TOP_K


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m filing_search")
    parser.add_argument("ticker")
    parser.add_argument("question")
    parser.add_argument("--top-k", type=int, default=TOP_K)
    parser.add_argument("--only-10k", action="store_true")
    parser.add_argument("--splitter", choices=index.SPLITTERS, default=SPLITTER)
    parser.add_argument(
        "--rewrite",
        action=argparse.BooleanOptionalAction,
        default=REWRITE,
        help="add filing terms to the question",
    )
    parser.add_argument(
        "--reranker",
        choices=[*RERANKERS, "none"],
        default=RERANKER or "none",
        help="second model that reorders the results; none is fastest",
    )
    args = parser.parse_args()
    try:
        results = search_filings(
            args.ticker,
            args.question,
            args.top_k,
            only_10k=args.only_10k,
            splitter=args.splitter,
            rewrite=args.rewrite,
            reranker=None if args.reranker == "none" else args.reranker,
        )
    except (index.IndexNotReady, RerankerNotReady) as error:
        parser.exit(1, f"{error}\n")
    print(f"Searched for: {results[0].searched}")
    for result in results:
        p = result.passage
        print(f"\n{result.score:.3f}  {p.citation}  {p.source.file}")
        print(p.embedded_text)


if __name__ == "__main__":
    main()
