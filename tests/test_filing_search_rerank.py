"""Reordering results. The offline tests use a fake reranker; the ones marked
`model` check the real ones."""

import pytest

from filing_search import index, search_filings, settings
from filing_search.rerank import cross_encoder
from tests.test_filing_search_index import WordEmbedding


class LongestFirst:
    """Prefers long passages, and records what it was asked."""

    def __init__(self):
        self.question = None
        self.seen = 0

    def scores(self, question, passages):
        self.question, self.seen = question, len(passages)
        return [float(len(p.text)) for p in passages]


@pytest.fixture(scope="module")
def fake(tmp_path_factory):
    folder = tmp_path_factory.mktemp("indexes")
    model = WordEmbedding()
    index.build("AAPL", "structured", model=model, folder=folder)
    return {"model": model, "folder": folder}


def test_reranker_reorders_the_best_candidates(fake):
    question = "How much was spent on new products?"
    candidates = search_filings("AAPL", question, settings.RERANK_CANDIDATES, **fake)
    reranker = LongestFirst()
    results = search_filings("AAPL", question, 5, reranker=reranker, **fake)
    lengths = sorted((len(c.passage.text) for c in candidates), reverse=True)
    assert reranker.seen == settings.RERANK_CANDIDATES
    assert [len(r.passage.text) for r in results] == lengths[:5]
    assert [r.score for r in results] == [float(n) for n in lengths[:5]]


def test_index_gets_the_added_terms_and_the_reranker_the_question(fake):
    question = "How much was spent on new products?"
    reranker = LongestFirst()
    [result] = search_filings("AAPL", question, 1, rewrite=True, reranker=reranker, **fake)
    assert reranker.question == question
    assert result.searched == f"{question} (research and development)"
    [plain] = search_filings("AAPL", question, 1, rewrite=False, **fake)
    assert plain.searched == question


def test_unknown_reranker_is_refused(fake):
    with pytest.raises(ValueError, match="Unknown reranker"):
        search_filings("AAPL", "revenue", reranker="best", **fake)


# --- With the real models ----------------------------------------------------

real_models = pytest.mark.parametrize("name", settings.RERANKERS.values())


@pytest.mark.model
@real_models
def test_prefers_the_passage_with_the_answer(name):
    found = index.passages("AAPL", "structured")
    answer = next(p for p in found if p.text.startswith("Research and Development\nR&D"))
    others = [p for p in found if p.section == "Item 1A"][:3]
    scores = cross_encoder(name).scores("Why did R&D expense rise?", [*others, answer])
    assert max(scores) == scores[-1]


@pytest.mark.model
@real_models
def test_no_part_is_longer_than_the_model_reads(name):
    encoder = cross_encoder(name)
    question = "How much did it cost, and why? " * 10
    longest = sorted(index.passages("COF", "structured"), key=lambda p: -p.token_count)[:40]
    cut = 0
    for passage in longest:
        parts = encoder.parts(question, passage)
        cut += len(parts) > 1
        assert all(encoder.size(question, part) <= encoder.limit for part in parts)
        # Together the parts hold every word, and each starts with the heading.
        words = passage.text.split()
        bodies = [part.removeprefix(passage.heading).split() for part in parts]
        assert all(part.startswith(passage.heading) for part in parts)
        assert set(words) == {w for body in bodies for w in body}
        assert bodies[0] == words[: len(bodies[0])] and bodies[-1][-1] == words[-1]
    # Only the small model has a limit short enough to matter.
    assert cut == (len(longest) if encoder.limit == 512 else 0)


@pytest.mark.model
def test_an_answer_at_the_end_of_a_long_passage_is_still_read():
    encoder = cross_encoder(settings.RERANKERS["small"])
    passage = max(index.passages("COF", "structured"), key=lambda p: p.token_count)
    question = "What colour is the lighthouse on the northern shore of the island?"
    filler = " ".join(passage.text.split()[:330])
    answer = "The lighthouse on the northern shore of the island is green."
    with_answer = passage.model_copy(update={"text": f"{filler} {filler} {answer}"})
    without = passage.model_copy(update={"text": f"{filler} {filler}"})
    assert encoder.size(question, with_answer.embedded_text) > encoder.limit
    high, low = encoder.scores(question, [with_answer, without])
    assert high > low + 1


@pytest.mark.model
@real_models
def test_a_score_does_not_depend_on_the_other_passages(name):
    encoder = cross_encoder(name)
    found = index.passages("AAPL", "structured")[100:104]
    question = "What were net sales?"
    alone = [encoder.scores(question, [p])[0] for p in found]
    assert encoder.scores(question, found) == pytest.approx(alone)
