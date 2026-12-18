from block_markdown import markdown_to_blocks
import unittest
from block_markdown import block_to_block_type, markdown_to_blocks, BlockType

class TestBlocks(unittest.TestCase):
    def test_heading(self) -> None:
        markdown = "##### This is a heading"
        self.assertEqual(block_to_block_type(markdown), BlockType.HEADING)

    def test_code(self) -> None:
        markdown = "```def my_func()```"
        self.assertEqual(block_to_block_type(markdown), BlockType.CODE)

    def test_quote(self) -> None:
        markdown = "> With great power comes great responsibility"
        self.assertEqual(block_to_block_type(markdown), BlockType.QUOTE)

    def test_ordered_list(self) -> None:
        test_cases = [
        ("1. Introduction", BlockType.OLIST),
        ("2. Overview", BlockType.OLIST),
        ("12. Chapter title", BlockType.OLIST),
        ("123. Something", BlockType.OLIST),
        ("0. Starting with zero", BlockType.OLIST),
        ("Introduction 1.", BlockType.PARAGRAPH),
        ("abc 12. test", BlockType.PARAGRAPH),
        (".1 Introduction", BlockType.PARAGRAPH),
        ("1 Introduction", BlockType.PARAGRAPH),
        ("No number here", BlockType.PARAGRAPH),
        ("", BlockType.PARAGRAPH),
        ]
        for markdown, expected in test_cases:
            result = block_to_block_type(markdown)
            self.assertEqual(result, expected)

    def test_markdown_to_blocks(self) -> None:
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )