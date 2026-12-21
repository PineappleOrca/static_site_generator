import unittest
from block_markdown import block_to_block_type, markdown_to_blocks, BlockType, markdown_to_html_node

class TestBlocks(unittest.TestCase):
    def test_heading(self) -> None:
        test_cases = [
            ("# Heading 1", BlockType.HEADING),
            ("##### This is a heading", BlockType.HEADING),
            ("###### Heading 6", BlockType.HEADING),
            ("# Heading # with # hashes # everywhere", BlockType.HEADING),
            ("####### Too many hashes", BlockType.PARAGRAPH),
            ("#NoSpace", BlockType.PARAGRAPH),
            ("# ", BlockType.PARAGRAPH),
            ("#   ", BlockType.PARAGRAPH),
        ]
        for markdown, expected in test_cases:
            with self.subTest(markdown=markdown):
                self.assertEqual(block_to_block_type(markdown), expected)

    def test_code(self) -> None:
        test_cases = [
            ("```\ndef my_func():\n    return 1\n```", BlockType.CODE),
            ("```\n```", BlockType.CODE),
            ("```def my_func()```", BlockType.PARAGRAPH),
            ("```", BlockType.PARAGRAPH),
            ("```\nunclosed code", BlockType.PARAGRAPH),
            ("```python\ndef my_func()\n```", BlockType.PARAGRAPH),
            ("```\ndef my_func()```", BlockType.PARAGRAPH),
        ]
        for markdown, expected in test_cases:
            with self.subTest(markdown=markdown):
                self.assertEqual(block_to_block_type(markdown), expected)

    def test_quote(self) -> None:
        test_cases = [
            ("> With great power comes great responsibility", BlockType.QUOTE),
            (">No space after >", BlockType.QUOTE),
            ("> Line 1\n> Line 2", BlockType.QUOTE),
            (">Line 1\n> Line 2", BlockType.QUOTE),
            ("> Line 1\n>\n> Line 2", BlockType.QUOTE),
            ("> Line 1\nNot a quote", BlockType.PARAGRAPH),
            (">", BlockType.PARAGRAPH),
            ("> ", BlockType.PARAGRAPH),
        ]
        for markdown, expected in test_cases:
            with self.subTest(markdown=markdown):
                self.assertEqual(block_to_block_type(markdown), expected)

    def test_unordered_list(self) -> None:
        test_cases = [
            ("- First item", BlockType.UOLIST),
            ("- First item\n- Second item\n- Third item", BlockType.UOLIST),
            ("-No space", BlockType.PARAGRAPH),
            ("- First item\nNot a list item", BlockType.PARAGRAPH),
            ("* Star item", BlockType.PARAGRAPH),
        ]
        for markdown, expected in test_cases:
            with self.subTest(markdown=markdown):
                self.assertEqual(block_to_block_type(markdown), expected)

    def test_ordered_list(self) -> None:
        test_cases = [
            ("1. Introduction", BlockType.OLIST),
            ("1. First\n2. Second\n3. Third", BlockType.OLIST),
            (
                "\n".join(f"{i}. Item {i}" for i in range(1, 12)),
                BlockType.OLIST,
            ),
            ("2. Overview", BlockType.PARAGRAPH),
            ("0. Starting with zero", BlockType.PARAGRAPH),
            ("1. First\n3. Skipped two", BlockType.PARAGRAPH),
            ("1. First\n2.No space", BlockType.PARAGRAPH),
            ("1. First\nNot an item", BlockType.PARAGRAPH),
            ("Introduction 1.", BlockType.PARAGRAPH),
            ("abc 12. test", BlockType.PARAGRAPH),
            (".1 Introduction", BlockType.PARAGRAPH),
            ("1 Introduction", BlockType.PARAGRAPH),
            ("No number here", BlockType.PARAGRAPH),
            ("", BlockType.PARAGRAPH),
        ]
        for markdown, expected in test_cases:
            with self.subTest(markdown=markdown):
                self.assertEqual(block_to_block_type(markdown), expected)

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

    def test_paragraphs(self):
        md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )