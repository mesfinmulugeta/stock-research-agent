"""Fetches the filings that are newer than a company's latest 10-K in data/.

    python scripts/fetch_filings.py NVDA            # or several tickers

For each ticker it saves, in data/filings/<TICKER>/:

- every 10-Q filed after the latest 10-K already there (by AS_OF);
- the latest earnings press release (exhibit 99.1 of an Item 2.02 8-K).

Only filings made by AS_OF, the project's price date, are used, so running it
again gives the same files. Each filing becomes a .txt (one block per line, table
cells joined with " | ", like the 10-K text), a .json with its metadata, and the
raw .htm, which is gitignored. File names give the period end, because a filing
year alone is ambiguous: COF_2026_10-K covers fiscal 2025.

The 10-Ks come from scripts/fetch.sh. This script uses EdgarTools instead of
InvestSkill's fetch-edgar.js, so it needs no Node. Set EDGAR_IDENTITY in your
shell ("Name email@example.com"); never write its value in this repo.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import lxml.html

AS_OF = date(2026, 12, 16)
FILINGS = Path(__file__).resolve().parent.parent / "data" / "filings"
# A release comes out within about two months of its quarter's end.
MAX_RELEASE_LAG = timedelta(days=75)

BLOCKS = {
    "address", "article", "blockquote", "body", "br", "center", "dd", "div", "dl",
    "dt", "h1", "h2", "h3", "h4", "h5", "h6", "hr", "li", "ol", "p", "pre",
    "section", "table", "ul",
}  # fmt: skip
SKIPPED = {"head", "script", "style", "title", "ix:header"}


def html_to_text(html: str) -> str:
    """Visible text: one block per line, and one line per table row."""
    # Bytes, because lxml refuses a string that declares its own encoding.
    parser = lxml.html.HTMLParser(encoding="utf-8", huge_tree=True)
    root = lxml.html.document_fromstring(html.encode("utf-8"), parser=parser)
    lines: list[str] = []
    inline: list[str] = []

    def flush() -> None:
        if text := _squash("".join(inline)):
            lines.append(text)
        inline.clear()

    def walk(node: Any) -> None:
        if not _is_visible(node):
            return
        if node.tag == "tr":
            flush()
            cells = (_cell_text(c) for c in node if c.tag in ("td", "th"))
            if row := " | ".join(c for c in cells if c):
                lines.append(row)
            return
        if node.tag in BLOCKS:
            flush()
        inline.append(node.text or "")
        for child in node:
            walk(child)
            inline.append(child.tail or "")
        if node.tag in BLOCKS:
            flush()

    walk(root)
    flush()
    return "\n\n".join(lines) + "\n"


def _cell_text(cell: Any) -> str:
    """All of a cell's text on one line, with a space where a block breaks."""
    parts: list[str] = []

    def walk(node: Any) -> None:
        if not _is_visible(node):
            return
        gap = " " if node.tag in BLOCKS or node.tag in ("tr", "td", "th") else ""
        parts.extend((gap, node.text or ""))
        for child in node:
            walk(child)
            parts.append(child.tail or "")
        parts.append(gap)

    walk(cell)
    return _squash("".join(parts))


def _is_visible(node: Any) -> bool:
    # Comments and processing instructions have a function as their tag.
    if not isinstance(node.tag, str) or node.tag in SKIPPED:
        return False
    return "display:none" not in (node.get("style") or "").replace(" ", "").lower()


def _squash(text: str) -> str:
    return " ".join(text.replace("\u200b", "").split())


def newer_10qs(filings: list[Any], after: date, as_of: date) -> list[Any]:
    """The 10-Qs filed after the 10-K and by `as_of`, oldest first."""
    kept = [f for f in filings if f.form == "10-Q" and after < f.filing_date <= as_of]
    return sorted(kept, key=lambda f: f.filing_date)


def latest_10k_filed(folder: Path, as_of: date) -> date:
    """When the newest saved 10-K filed by `as_of` was filed."""
    filed = [
        date.fromisoformat(json.loads(p.read_text())["filed"])
        for p in folder.glob("*_10-K.json")
    ]
    if not (kept := [d for d in filed if d <= as_of]):
        raise LookupError(f"No 10-K filed by {as_of} in {folder}. Run scripts/fetch.sh")
    return max(kept)


def latest_earnings_8k(filings: list[Any], as_of: date) -> Any:
    """The newest 8-K filed by `as_of` that reports results (Item 2.02)."""
    kept = [
        f
        for f in filings
        if f.form == "8-K"
        and f.filing_date <= as_of
        and "2.02" in re.split(r"[,\s]+", f.items or "")
    ]
    if not kept:
        raise LookupError(f"No Item 2.02 8-K filed by {as_of}")
    return max(kept, key=lambda f: f.filing_date)


def release_period_end(text: str, filed: date) -> date:
    """The quarter end a press release reports on.

    An 8-K's own "period of report" is the day of the announcement, so the date
    has to come from the release: the latest full date in it that is before the
    filing date, not older than MAX_RELEASE_LAG, and used as a period end.
    """
    month = (
        "January|February|March|April|May|June|July|August|September|October"
        "|November|December"
    )
    found = set()
    for name, day, year in re.findall(rf"({month}) (\d{{1,2}}), ?(\d{{4}})", text):
        when = date(int(year), month.split("|").index(name) + 1, int(day))
        ended = re.search(rf"\b(ended|as of|at) {name} {day}, ?{year}", text, re.I)
        if ended and filed - MAX_RELEASE_LAG <= when < filed:
            found.add(when)
    if len(found) != 1:
        raise ValueError(f"Expected one period end, found {sorted(map(str, found))}")
    return found.pop()


def save(
    ticker: str, filing: Any, html: str, url: str, period_end: date, exhibit: str = ""
) -> Path:
    """Write the .txt, .json and .htm for one document."""
    kind = "earnings-release" if exhibit else filing.form
    base = FILINGS / ticker / f"{ticker}_{kind}_{period_end}"
    form = f"{filing.form} {exhibit}".strip()
    source = (
        f"SEC EDGAR {form} ({filing.company}), filed {filing.filing_date}, "
        f"accession {filing.accession_no}"
    )
    folder = url.rsplit("/", 1)[0]
    metadata = {
        "ticker": ticker,
        "entity": filing.company,
        "cik": f"{filing.cik:010d}",
        "form": form,
        "period_end": str(period_end),
        "filed": str(filing.filing_date),
        "accession": filing.accession_no,
        "document_url": url,
        "index_url": f"{folder}/{filing.accession_no}-index.htm",
        "retrieved": str(date.today()),
        "data_and_sources": {
            "As of": str(period_end),
            "Source": source,
            "Retrieval": "downloaded with scripts/fetch_filings.py",
            "Confidence": "HIGH",
        },
    }
    base.with_name(base.name + ".htm").write_text(html, encoding="utf-8")
    text_path = base.with_name(base.name + ".txt")
    text_path.write_text(html_to_text(html), encoding="utf-8")
    base.with_name(base.name + ".json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return text_path


def fetch(ticker: str) -> list[Path]:
    """Download one company's newer 10-Qs and its latest earnings release."""
    from edgar import Company  # Imported here so the tests don't load it.

    ten_k_filed = latest_10k_filed(FILINGS / ticker, AS_OF)
    filings = list(Company(ticker).get_filings(form=["10-Q", "8-K"], amendments=False))

    saved = []
    for filing in newer_10qs(filings, ten_k_filed, AS_OF):
        document = filing.document
        period_end = date.fromisoformat(str(filing.report_date))
        saved.append(save(ticker, filing, document.content, document.url, period_end))

    filing = latest_earnings_8k(filings, AS_OF)
    exhibits = [
        a for a in filing.attachments if a.document_type in ("EX-99.1", "EX-99")
    ]
    if len(exhibits) != 1:
        raise LookupError(f"{ticker}: expected one EX-99.1, found {len(exhibits)}")
    html = exhibits[0].content
    period_end = release_period_end(html_to_text(html), filing.filing_date)
    exhibit = exhibits[0].document_type
    saved.append(save(ticker, filing, html, exhibits[0].url, period_end, exhibit))
    return saved


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("tickers", nargs="+", type=str.upper)
    tickers = parser.parse_args().tickers
    if not os.environ.get("EDGAR_IDENTITY"):
        sys.exit("Error: EDGAR_IDENTITY is not set. Set it in your shell, not here.")
    for ticker in tickers:
        for path in fetch(ticker):
            print(path.relative_to(FILINGS.parent.parent))


if __name__ == "__main__":
    main()
