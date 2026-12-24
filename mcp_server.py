"""MCP server that exposes edgar_facts to an AI agent.

MCP (Model Context Protocol) is the standard way to give an AI model tools. This
server is deliberately thin: it has one tool, which calls get_facts and returns
its records unchanged. All rules stay in the library, so the agent and the
verifier, which imports the library directly, can never get different answers.

Run it with `python mcp_server.py`. It needs EDGAR_IDENTITY in the environment.
"""

from mcp.server.fastmcp import FastMCP

from edgar_facts import Fact, MissingFact, get_facts

mcp = FastMCP("edgar-facts")


# The docstring below is what the model reads when deciding how to use the tool.
@mcp.tool()
def get_financial_facts(
    ticker: str, concept: str, periods: int = 1, as_of: str | None = None
) -> list[Fact | MissingFact]:
    """Get a reported financial figure from a US company's 10-K filings.

    Returns one record per fiscal year, newest first. A record with status
    "found" has the value in whole units, its exact period, and the filing
    accession number and XBRL lines to cite. A record with status "missing" has
    the reason: report it as missing, and don't substitute another figure.

    Args:
        ticker: Stock ticker, e.g. "AAPL".
        concept: For any company: revenue, net_income, eps_diluted,
            eps_diluted_continuing, interest_expense, cash, total_debt, buybacks,
            shares_cover, shares_period_end. Non-banks only: gross_profit,
            operating_income, operating_cash_flow, capex, inventory. Banks only:
            net_interest_income, noninterest_income, provision, deposits,
            cet1_ratio.
        periods: Number of fiscal years, counting back from the latest.
        as_of: Use only filings made on or before this date (YYYY-MM-DD).
    """
    return get_facts(ticker, concept, periods, as_of=as_of)


if __name__ == "__main__":
    mcp.run()
