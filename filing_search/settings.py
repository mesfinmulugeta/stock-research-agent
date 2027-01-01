"""Every setting that affects search results, in one place.

These are defaults, not tuned values. evals/filing_questions.json has only 13
answerable questions, so tuning to them would fit the test, not the task.
"""

from pathlib import Path

ROOT = Path(__file__).parent.parent
FILINGS = ROOT / "data" / "filings"

MODEL = "BAAI/bge-small-en-v1.5"
TOKENIZER = Path(__file__).parent / "tokenizers" / f"{MODEL.split('/')[-1]}.json"
"""A copy of the model's own tokenizer, so splitting needs no download."""

MAX_TOKENS = 512
"""The model ignores anything beyond this, so no passage may be longer."""

NAIVE_WORDS = 300
NAIVE_OVERLAP = 50

CACHE = ROOT / ".cache"
"""Git-ignored. Holds the downloaded model and the indexes."""
MODEL_CACHE = CACHE / "models"
INDEXES = CACHE / "indexes"

SPLITTER = "structured"
TOP_K = 5

REWRITE = True
"""Add filing terms to the question before searching the index."""

RERANKERS = {
    "small": "Xenova/ms-marco-MiniLM-L-6-v2",
    "large": "BAAI/bge-reranker-v2-m3-int8",
}
RERANKER: str | None = "large"
"""Which of these rereads the results, or None for a fast search without."""
RERANK_CANDIDATES = 50
"""How many passages it rereads. One ranked lower than this can't be rescued."""
RERANK_OVERLAP = 0.25
"""Shared between the parts of a passage too long for the reranker."""
