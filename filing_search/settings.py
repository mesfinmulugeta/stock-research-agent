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
