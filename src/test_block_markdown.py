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


    def test_headings(self):
        md = """
# Heading 1

###### Heading 6 with **bold** and _italic_ text
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading 1</h1><h6>Heading 6 with <b>bold</b> and <i>italic</i> text</h6></div>",
        )

    def test_quotes(self):
        md = """
> This is a quote
> with **bold** text
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote with <b>bold</b> text</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- First item
- Second item with `code`
- Third item with a [link](https://www.boot.dev)
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><ul><li>First item</li><li>Second item with <code>code</code></li><li>Third item with a <a href="https://www.boot.dev">link</a></li></ul></div>',
        )

    def test_ordered_list(self):
        md = """
1. First item
2. Second item with **bold**
3. Third item with _italic_
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First item</li><li>Second item with <b>bold</b></li><li>Third item with <i>italic</i></li></ol></div>",
        )

    def test_mixed_blocks_wrapped_in_single_div(self):
        md = """
# Title

A paragraph with a `code` span.

> A quote

- Item one
- Item two

1. Step one
2. Step two

![image](https://i.imgur.com/zjjcJKZ.png)
"""

        node = markdown_to_html_node(md)
        self.assertEqual(node.tag, "div")
        self.assertEqual(len(node.children), 6)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><h1>Title</h1><p>A paragraph with a <code>code</code> span.</p>'
            '<blockquote>A quote</blockquote><ul><li>Item one</li><li>Item two</li></ul>'
            '<ol><li>Step one</li><li>Step two</li></ol>'
            '<p><img src="https://i.imgur.com/zjjcJKZ.png" alt="image"></p></div>',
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