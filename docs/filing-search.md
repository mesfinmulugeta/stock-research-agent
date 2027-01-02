# How `filing_search` works

`filing_search` finds the passages in the saved SEC filings that fit a question
best, and says exactly where each one is. It reads only the files in
`data/filings/` and runs on your computer, with no LLM and no API key. It doesn't
answer the question: you, or later the agent, read the passages.

This page describes the parts and how they work together. For the reasons and
trade-offs, see [design.md section 3.12](design.md#312-filing_search-finding-passages-in-the-filings).
For the scores, see [notes/filing-search.md](../notes/filing-search.md).

## A small example

```bash
python -m filing_search COF "How much did it write off?"
```

1. **Rewriting** adds the filing's own words. The index is searched for
   `How much did it write off? (net charge-offs; net charge-off rate)`.
2. **The index** returns the 50 closest of Capital One's 2,029 passages.
3. **The reranker** reads those 50 next to your question and reorders them.
4. You get the best 5, each with a citation. The first two are:

| Score | Citation | What it holds |
|---|---|---|
| -4.000 | `[10-K FY2025, Item 8, l.6774-6776]` | The rules for when a loan is written off. No amount |
| -4.856 | `[10-Q 2026-06-30, Part I Item 2, l.2285-2321]` | Table 25, with net charge-offs of $3,642 million for the quarter |

So the best-ranked passage isn't always the one you need. Read before using.

## Words used here

- **Passage**: a piece of a filing, at most 512 tokens. A token is a word or part
  of one.
- **Embedding**: a list of numbers that stands for a text's meaning. Texts with
  similar meanings get similar numbers.
- **Index**: all of one company's passages with their embeddings.
- **Reranker**: a slower model that reads a question and a passage together and
  scores how well they fit.

## The parts

Arrows show what is passed along. Building happens once, and again when the
filings or the splitting change. Searching happens for every question.

```mermaid
flowchart TB
    filings[("Saved filings<br/>.txt and .json")]
    subgraph once["Once: build"]
        splitters["Splitters"]
        embed["Embedding model"]
    end
    index[("Index<br/>one per company and splitter")]
    subgraph every["Every search"]
        rewriting["Rewriting"]
        search["search_filings"]
        reranker["Reranker"]
    end
    scoring["Scoring"]
    facts["edgar_facts<br/>separate package, for figures"]

    filings -->|"lines of text"| once
    splitters -->|"passages"| embed
    once -->|"passages with embeddings"| index
    filings -->|"abbreviations"| rewriting
    rewriting -->|"question with added terms"| search
    index -->|"50 closest passages"| search
    search -->|"question and 50 passages"| reranker
    reranker -->|"50 new scores"| search
    search -->|"ranked results"| scoring
    facts ~~~ scoring
```

Two things the picture leaves out:

- The embedding model also runs on every search, to embed the question.
- `edgar_facts` shares no code or data with `filing_search`. It looks up reported
  figures in the SEC's structured data, and `filing_search` finds text.

## The modules

All are in `filing_search/`.

| File | Responsible for | Main function or class | Open it when |
|---|---|---|---|
| `api.py` | The search, from question to results | `search_filings` | You want to follow a search. Start here |
| `__main__.py` | The command line | `main` | You want to add an option |
| `settings.py` | Every default: models, sizes, what is on | constants such as `RERANKER` | You want to change a default |
| `models.py` | The records passed around | `Source`, `Passage`, `Result` | You wonder what a field means |
| `documents.py` | Reading a filing and labelling each line with its Item | `load`, `sections` | A citation names the wrong Item, or you add a company |
| `structured.py` | The default splitter: cuts at headings, paragraphs and tables | `split` | A passage is cut in an odd place |
| `naive.py` | The simple splitter to compare with: 300 words at a time | `split` | Rarely |
| `tokens.py` | Counting tokens as the embedding model does | `count` | Rarely |
| `index.py` | Embedding, saving and loading the indexes | `build`, `load` | You see an `IndexNotReady` error, or change the embedding model |
| `build.py` | The command that rebuilds every index | `main` | Rarely |
| `rewrite.py` | Adding filing terms to a question | `rewrite` | A term was added that shouldn't be, or is missing |
| `glossary.toml` | The list of general finance terms | | You want to add a term. Read its header first |
| `rerank.py` | Running the reranking model | `CrossEncoder` | You want to try another reranker |
| `score.py` | Scoring every kind of search on the test questions | `is_hit`, `run` | You want to know what counts as found |

`tokenizers/` holds a copy of the embedding model's tokenizer, used by `tokens.py`.

## Workflows

### (a) Build the indexes

```bash
python -m filing_search.build
```

```mermaid
flowchart TB
    files[("data/filings")] --> load["documents.load"]
    load --> label["documents.sections"]
    label --> split["split<br/>structured or naive"]
    split --> node["Embedding model"]
    node --> saved[(".cache/indexes")]
    split --> print["Fingerprint<br/>of the passages"]
    print --> saved
```

1. `build.main` calls `index.build` for each splitter and company: three
   splitters (see below) and four companies, so 12 indexes.
2. `documents.load` reads each `.txt` with its `.json`, which has the form, dates
   and accession number.
3. The splitter calls `documents.sections` to label every line with its Item,
   then cuts the lines into `Passage` records.
4. The model embeds each passage's `embedded_text`, and LlamaIndex saves the
   result as JSON files in `.cache/indexes/<splitter>/<TICKER>/`.
5. Last, `index.build` writes `fingerprint.txt`: a hash of the passages and the
   model's name. Workflow (d) uses it.

The third splitter, `structured-no-label`, makes the same cuts as `structured`
without the line that names the company and period. It exists only for scoring.

### (b) Answer a question

From the command line, as above, or from Python:

```python
from filing_search import search_filings

results = search_filings("COF", "How much did it write off?")
results[0].passage.citation   # '[10-K FY2025, Item 8, l.6774-6776]'
```

```mermaid
flowchart TB
    ask["Question and ticker"] --> api["search_filings"]
    api --> rw["rewrite<br/>turn off with<br/>--no-rewrite"]
    rw --> load["index.load<br/>checks the fingerprint"]
    load --> embed["Embed the question"]
    embed --> near["50 closest passages<br/>10-Ks only with<br/>--only-10k"]
    near --> rr["CrossEncoder.scores<br/>turn off with<br/>--reranker none"]
    rr --> sort["Sort by new score"]
    sort --> out["Best 5 results<br/>with citations"]
```

1. `search_filings` checks its arguments, and refuses an unknown ticker.
2. `rewrite` adds terms in brackets after the question. They come from
   `abbreviations`, which the company defines in its own filings, and from
   `glossary.toml`. The question itself is never changed.
3. `index.load` opens the company's index, or raises `IndexNotReady`. This
   happens once per process.
4. The model embeds the question with its added terms, and LlamaIndex returns the
   50 closest passages (`RERANK_CANDIDATES`).
5. `CrossEncoder.scores` scores each of the 50 against the question **as you
   asked it**, without the added terms. A passage too long for the model is
   scored in parts, and the best part counts.
6. `search_filings` sorts by the new scores and returns the first `top_k` as
   `Result` records. `Passage.citation` makes the citation.

The off switches:

| Command line | Python | Effect |
|---|---|---|
| `--no-rewrite` | `rewrite=False` | Step 2 is skipped |
| `--reranker none` | `reranker=None` | Step 5 is skipped, and step 4 returns only `top_k` passages. Fast |
| `--reranker small` | `reranker="small"` | Step 5 uses a smaller, faster model |
| `--only-10k` | `only_10k=True` | Step 4 leaves out 10-Qs and earnings releases. Every 10-K stays, whatever its year |

```bash
python -m filing_search COF "How much did it write off?" --no-rewrite --reranker none --only-10k
```

### (c) Score the search

```bash
python -m filing_search.score --set mes
```

This scores one question set in about 3 minutes. Without `--set` it scores all
three, in about 20. Add `--save FILE` to keep every detail.

```mermaid
flowchart TB
    sets[("evals/<br/>question sets")] --> run["score.run"]
    variants["VARIANTS<br/>15 kinds of search"] --> run
    run --> search["search_filings"]
    search --> hit["is_hit<br/>on each result"]
    hit --> rank["Rank of the<br/>first hit"]
    rank --> report["report<br/>tables"]
    rank --> save[("--save FILE")]
```

1. `main` reads the sets: `original` (15 questions), `holdout` (20, still a
   draft) and `mes` (the project owner's 8). Each question has an answer and the
   lines that hold it.
2. `run` tries every entry in `VARIANTS`: each splitter, with and without
   rewriting and each reranker.
3. `score` calls `search_filings` for each question, and `is_hit` tests each
   result. A passage is a hit if it comes from the right filing and holds the
   answer at a cited place. For text that means every full sentence line there,
   and for a table, a cited line with the figure.
4. `part_ranks` and `full_rank` handle questions with several parts: a question
   counts as found at the rank where every part has turned up.
5. `report` prints how many answers are in the top 1, 3 and 5. Questions without
   an answer in the filings are reported apart.

### (d) Add a filing or change a splitter

An index is a copy, so it can fall behind the filings or the code. A search
refuses such an index instead of returning old passages.

```mermaid
flowchart TB
    change["Filing or splitter changes"] --> search["Next search:<br/>index.load"]
    search --> again["Split the filings again<br/>and hash the passages"]
    again --> same{"Same as<br/>fingerprint.txt?"}
    same -->|"yes"| go["Search"]
    same -->|"no"| stop["IndexNotReady:<br/>out of date"]
    stop --> build["python -m<br/>filing_search.build"]
    build --> search
```

**To add a filing:**

1. Put its `.txt` and `.json` in `data/filings/<TICKER>/`.
   `scripts/fetch_filings.py` does this for 10-Qs and earnings releases, but only
   for filings made by its `AS_OF` date, 2026-12-16.
2. A company needs at least one 10-K and can have several. `documents.load` works
   out fiscal years from them. For a 10-Q or release, it counts from the latest
   10-K year end before it. The year is in `Source.fiscal_year` and in every 10-K
   citation.
   `documents.load` refuses the same accession number twice, two filings with the
   same form and period, and a `.json` it can't read. The error names the files.
3. Rebuild with `python -m filing_search.build`, then run `pytest`. The splitter
   tests run on every filing in the folder.

**To change a splitter:** edit it, run `pytest`, rebuild, then score. Never change
a splitter to suit the test questions.

| You changed | Rebuild? |
|---|---|
| A filing, a splitter, `documents.py`, `MAX_TOKENS`, `NAIVE_WORDS`, `NAIVE_OVERLAP` or `MODEL` | Yes |
| The glossary, `rewrite.py`, the reranker, `REWRITE` or `TOP_K` | No. They act after the index is built |

If you replace a filing's `.txt`, its line numbers may move. Then the test
questions cite the wrong lines, and `tests/test_filing_questions.py` catches some
of that, not all.

## The records

These are from the example at the top, with long text cut at `…`.

**`Source`** says which filing. **`Passage`** is a piece of it:

```json
{
  "source": {
    "ticker": "COF",
    "form": "10-K",
    "fiscal_year": 2025,
    "period_end": "2025-12-31",
    "filed": "2026-02-19",
    "accession": "0000927628-26-000024",
    "file": "data/filings/COF/COF_2026_10-K.txt"
  },
  "section": "Item 8",
  "subheading": "NOTE 1—SUMMARY OF SIGNIFICANT ACCOUNTING POLICIES, Charge-Offs",
  "heading": "COF 10-K, period ended December 31, 2025 | Item 8 | NOTE 1—SUMMARY OF …",
  "text": "•Consumer banking loans: We generally charge off consumer banking loans at …",
  "line_numbers": [6774, 6776]
}
```

Two fields are easy to mix up. `subheading` is the nearest heading found in the
filing. `heading` is text that the splitter adds in front so the models know
whose passage it is. A long table's title and column headings are repeated there
too. Both models read `embedded_text`, which is `heading` and then `text`.

**`Result`** is a passage that a search returned:

```json
{
  "passage": { "…": "the passage above" },
  "score": -3.9995498657226562,
  "searched": "How much did it write off? (net charge-offs; net charge-off rate)"
}
```

`score` only ranks the results of one search. With the reranker it can be
negative, and without it the same search gives about 0.8. Neither is the chance
that the passage holds the answer.

## Reading the code

1. `models.py`: what a passage and a result are.
2. `settings.py`: the defaults.
3. `api.py`: `search_filings`, the whole search in one function.
4. `index.py`: `build` and `load`.
5. `rewrite.py`, then `rerank.py`: the two steps around the index.
6. `naive.py`: a splitter in 58 lines.
7. `documents.py`, then `structured.py`: the longest part. Read `split`, `_pack`
   and `_units` first. The rest is rules for recognizing headings and tables.
8. `score.py`: read the text at the top, `is_hit` and `VARIANTS`. Most of the rest
   prints tables.

| Tests | Cover |
|---|---|
| `tests/test_filing_search_split.py` | `documents.py`, both splitters, `tokens.py` and citations |
| `tests/test_filing_search_index.py` | `index.py` and `api.py`, including refused indexes |
| `tests/test_filing_search_years.py` | A company with several 10-Ks, and files that are refused |
| `tests/test_filing_search_rewrite.py` | `rewrite.py` and the glossary |
| `tests/test_filing_search_rerank.py` | `rerank.py` and the default reranker |
| `tests/test_filing_search_score.py` | What counts as a hit |
| `tests/test_filing_questions.py` | That every test question cites real lines |
| `tests/test_fetch_filings.py` | `scripts/fetch_filings.py` |

`pytest` runs them offline, with a stand-in for the embedding model.
`pytest -m model` runs the few that need the real models.

## Limits

Search puts 22 of 40 test answers in the top 5, so it misses almost half, and it
always returns something even when the filings have no answer. Take reported
figures from `edgar_facts` where it covers them, and use `filing_search` for
explanations and for what `edgar_facts` doesn't cover. Read every passage before
relying on it.
