"""The server must add nothing to what the library returns."""

import asyncio

import pytest

from edgar_facts import get_facts
from mcp_server import mcp

from .expected import AS_OF


@pytest.mark.usefixtures("offline")
@pytest.mark.parametrize(
    ("ticker", "concept", "periods"),
    [("COF", "revenue", 2), ("COF", "gross_profit", 1), ("AAPL", "total_debt", 3)],
)
def test_tool_returns_get_facts_records_unchanged(ticker, concept, periods):
    args = {"ticker": ticker, "concept": concept, "periods": periods, "as_of": AS_OF}
    _, structured = asyncio.run(mcp.call_tool("get_financial_facts", args))
    records = get_facts(ticker, concept, periods, as_of=AS_OF)
    assert structured["result"] == [r.model_dump(mode="json") for r in records]


def test_server_has_exactly_one_tool():
    tools = asyncio.run(mcp.list_tools())
    assert [t.name for t in tools] == ["get_financial_facts"]
