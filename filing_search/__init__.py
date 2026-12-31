"""Finds passages in the saved filings that may answer a question.

A filing is cut into passages, and every passage keeps its place: the filing,
the Item and the lines in the .txt file. There are two ways to cut, to compare:

- naive.py: a fixed number of words, ignoring the document's structure.
- structured.py: at Items, headings, paragraphs and tables.

See docs/design.md section 3.12 for the decisions behind it.
"""
