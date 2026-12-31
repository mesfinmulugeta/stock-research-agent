"""Rebuilds every index: python -m filing_search.build"""

import time

from . import documents, index


def main() -> None:
    for splitter in index.SPLITTERS:
        for ticker in documents.tickers():
            start = time.monotonic()
            count = index.build(ticker, splitter)
            seconds = time.monotonic() - start
            print(f"{splitter:20} {ticker:5} {count:5} passages  {seconds:4.0f} s", flush=True)


if __name__ == "__main__":
    main()
