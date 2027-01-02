"""Building, loading and searching. A fake embedding keeps these offline; the
tests marked `model` check the real one."""

import json
import math
import re

import pytest
from llama_index.core.base.embeddings.base import BaseEmbedding
from llama_index.core.schema import MetadataMode

from filing_search import IndexNotReady, index, search_filings, settings, tokens

SPACE = 512


class WordEmbedding(BaseEmbedding):
    """Texts are close when they share words. Crude, but it can be predicted."""

    def _embed(self, text):
        vector = [0.0] * SPACE
        vector[-1] = 0.01  # So that a passage of numbers isn't all zeros.
        for word in re.findall(r"[a-z]{4,}", text.lower()):
            vector[int.from_bytes(word.encode(), "big") % (SPACE - 3)] = 1.0
        length = math.sqrt(sum(v * v for v in vector))
        return [v / length for v in vector]

    def _get_text_embedding(self, text):
        return self._embed(text)

    def _get_query_embedding(self, query):
        return self._embed(query)

    async def _aget_query_embedding(self, query):
        return self._embed(query)


@pytest.fixture(scope="module")
def fake(tmp_path_factory):
    """Keyword arguments that make a search use small, fake AAPL indexes,
    and no reranker, since the default one is a real model."""
    folder = tmp_path_factory.mktemp("indexes")
    model = WordEmbedding()
    for splitter in index.SPLITTERS:
        index.build("AAPL", splitter, model=model, folder=folder)
    return {"model": model, "folder": folder, "reranker": None}



@pytest.mark.parametrize("splitter", index.SPLITTERS)
def test_finds_the_passage_a_question_is_copied_from(fake, splitter):
    target = next(p for p in index.passages("AAPL", splitter) if "Google" in p.text)
    results = search_filings("AAPL", target.embedded_text, splitter=splitter, **fake)
    assert results[0].passage == target  # With its place in the filing intact.
    assert len(results) == settings.TOP_K
    scores = [r.score for r in results]
    assert scores == sorted(scores, reverse=True)


def test_top_k(fake):
    assert len(search_filings("aapl", "net sales", top_k=3, **fake)) == 3


def test_only_10k_leaves_out_other_filings(fake):
    release = next(
        p for p in index.passages("AAPL", "structured") if p.source.form == "8-K EX-99.1"
    )
    question = release.embedded_text
    everything = search_filings("AAPL", question, **fake)
    assert everything[0].passage == release
    limited = search_filings("AAPL", question, only_10k=True, **fake)
    assert len(limited) == settings.TOP_K
    assert {r.passage.source.form for r in limited} == {"10-K"}


def test_bad_requests_are_refused(fake):
    with pytest.raises(ValueError, match="No filings for TSLA"):
        search_filings("TSLA", "revenue", **fake)
    with pytest.raises(ValueError, match="Unknown splitter"):
        search_filings("AAPL", "revenue", splitter="best", **fake)
    with pytest.raises(ValueError, match="empty"):
        search_filings("AAPL", " ", **fake)


def test_a_missing_index_says_how_to_build_it(fake):
    with pytest.raises(IndexNotReady, match="python -m filing_search.build"):
        search_filings("NVDA", "revenue", **fake)


def test_an_index_from_other_passages_is_refused(tmp_path, monkeypatch):
    model = WordEmbedding()
    index.build("AAPL", "naive", model=model, folder=tmp_path)
    monkeypatch.setattr("filing_search.naive.NAIVE_WORDS", 200)
    with pytest.raises(IndexNotReady, match="out of date"):
        index.load("AAPL", "naive", model=model, folder=tmp_path)


def test_the_model_reads_the_passage_and_nothing_else():
    # LlamaIndex adds metadata to the text by default, past the 512 tokens.
    passage = index.passages("AAPL", "structured")[50]
    node = index._node(passage)
    assert node.get_content(MetadataMode.EMBED) == passage.embedded_text


def test_the_variant_without_labels_has_the_same_cuts():
    labelled = index.passages("COF", "structured")
    plain = index.passages("COF", "structured-no-label")
    assert [p.text for p in labelled] == [p.text for p in plain]
    for a, b in zip(labelled, plain):
        assert a.heading.split("\n")[1:] == (b.heading.split("\n") if b.heading else [])


# --- With the real model -----------------------------------------------------


@pytest.mark.model
def test_saved_tokenizer_is_the_models_own():
    index.embedding_model()  # Downloads the model if needed.
    [original] = settings.MODEL_CACHE.glob("*bge-small*/snapshots/*/tokenizer.json")
    assert json.loads(original.read_text()) == json.loads(settings.TOKENIZER.read_text())


@pytest.mark.model
def test_model_reads_up_to_512_tokens_and_no_further():
    model = index.embedding_model()
    words = settings.MAX_TOKENS - tokens.SPECIAL_TOKENS
    full = model.get_text_embedding("revenue " * words)
    assert model.get_text_embedding("revenue " * words + "risk") == pytest.approx(full)
    shorter = model.get_text_embedding("revenue " * (words - 1) + "risk")
    assert shorter != pytest.approx(full)


@pytest.mark.model
def test_questions_are_embedded_as_plain_text():
    # FastEmbed adds no instruction for this model. If a new version starts to,
    # scores change and must be recorded again.
    model = index.embedding_model()
    text = "What was net interest margin?"
    assert model.get_query_embedding(text) == pytest.approx(model.get_text_embedding(text))
