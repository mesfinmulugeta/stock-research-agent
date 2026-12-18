#!/usr/bin/env bash
# Fetch all inputs for one ticker: latest 10-K and fundamentals data pack.
#
#   scripts/fetch.sh AAPL
#
# Writes to data/filings/<TICKER>/ and data/fundamentals/<TICKER>/.
# Requires EDGAR_USER_AGENT in the environment and Node 18+.
set -euo pipefail

if [[ $# -ne 1 || ! $1 =~ ^[A-Za-z][A-Za-z.-]*$ ]]; then
  echo "Usage: scripts/fetch.sh <TICKER>" >&2
  exit 1
fi

if [[ -z "${EDGAR_USER_AGENT:-}" ]]; then
  echo "Error: EDGAR_USER_AGENT is not set. Set it in your shell, not in this repo." >&2
  exit 1
fi
export EDGAR_USER_AGENT

TICKER=$(printf '%s' "$1" | tr '[:lower:]' '[:upper:]')
ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
SKILL_SCRIPTS="$ROOT/../InvestSkill/scripts"

# --out must be absolute: the fetch scripts resolve relative paths against
# the InvestSkill clone, which must stay read-only.

# --out is the parent folder; the script adds <TICKER>/
node "$SKILL_SCRIPTS/fetch-edgar.js" "$TICKER" --form 10-K \
  --out "$ROOT/data/filings"

# --out is the target folder itself
node "$SKILL_SCRIPTS/fetch-fundamentals.js" "$TICKER" --json \
  --out "$ROOT/data/fundamentals/$TICKER"
