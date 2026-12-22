import unittest
from generate_page import extract_title

class TestBlocks(unittest.TestCase):
    def test_extract_tite(self) -> None:
        markdown = '# Hello'
        heading = extract_title(markdown)
        self.assertEqual('Hello', heading)

    def test_extract_title_no_heading(self) -> None:
        markdown = '## Hello'
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_extract_title_empty_markdown(self) -> None:
        markdown = ''
        with self.assertRaises(Exception):
            extract_title(markdown)
    