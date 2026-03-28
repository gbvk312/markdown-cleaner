import pytest
from markdown_cleaner.cleaner import MarkdownCleaner

class TestMarkdownCleaner:
    def test_trailing_whitespace(self):
        text = "Hello World  \nLine 2 \n"
        cleaned = MarkdownCleaner.clean_text(text)
        assert cleaned == "Hello World\nLine 2\n"

    def test_heading_spacing(self):
        text = "#Heading 1\n##   Heading 2\n###Heading 3  "
        cleaned = MarkdownCleaner.clean_text(text)
        assert cleaned == "# Heading 1\n## Heading 2\n### Heading 3\n"

    def test_collapse_empty_lines(self):
        text = "Line 1\n\n\n\nLine 2"
        cleaned = MarkdownCleaner.clean_text(text)
        assert cleaned == "Line 1\n\nLine 2\n"

    def test_eof_newline(self):
        text = "No newline here"
        cleaned = MarkdownCleaner.clean_text(text)
        assert cleaned == "No newline here\n"

    def test_already_clean(self):
        text = "# Heading\n\nSome text.\n"
        cleaned = MarkdownCleaner.clean_text(text)
        assert cleaned == text
