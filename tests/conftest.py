"""Shared fixtures. `offline` replaces the SEC with files in tests/fixtures/."""

import json
from pathlib import Path

import pytest

from edgar_facts import source
from edgar_facts.models import Filing

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def offline(monkeypatch):
    """Make get_facts read saved filings, so a test can't reach the network."""

    def find_10ks(ticker, as_of=None):
        data = json.loads((FIXTURES / f"{ticker}.json").read_text())
        filings = [Filing.model_validate(f) for f in data["filings"]]
        kept = tuple(f for f in filings if as_of is None or f.filed <= as_of)
        return source.CompanyFilings(data["sic"], kept)

    monkeypatch.setattr(source, "find_10ks", find_10ks)
    monkeypatch.setattr(source, "load", lambda filing: filing)
