import unittest
from inline import split_nodes_delimiter
from inline import extract_markdown_links
from inline import extract_markdown_images
from inline import split_nodes_image
from inline import split_nodes_link
from textnode import TextNode, TextType


class TestInline(unittest.TestCase):

    # 1. Basic happy path
    def test_split_nodes_delimiter_happy_path(self) -> None:
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    # 2. Delimiter at the beginning
    def test_delimiter_at_beginning(self) -> None:
        node = TextNode("`code` is here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("code", TextType.CODE),
            TextNode(" is here", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    # 3. Delimiter at the end
    def test_delimiter_at_end(self) -> None:
        node = TextNode("Here is `code`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("Here is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

    # 4. Only delimited text
    def test_only_delimited_text(self) -> None:
        node = TextNode("`code`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("code", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

    # 5. Multiple delimiters
    def test_multiple_delimiters(self) -> None:
        node = TextNode("This is `code` and this is `more code`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("This is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" and this is ", TextType.TEXT),
            TextNode("more code", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

    # 6. Bold delimiter
    def test_bold_delimiter(self) -> None:
        node = TextNode("This is **bold text** here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        answer = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold text", TextType.BOLD),
            TextNode(" here", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    # 7. Italic delimiter
    def test_italic_delimiter(self) -> None:
        node = TextNode("This is _italic text_ here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        answer = [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic text", TextType.ITALIC),
            TextNode(" here", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    # 8. Multiple different text nodes
    def test_multiple_text_nodes(self) -> None:
        nodes = [
            TextNode("First `code`", TextType.TEXT),
            TextNode("Second `block`", TextType.TEXT),
        ]
        new_nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        answer = [
            TextNode("First ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode("Second ", TextType.TEXT),
            TextNode("block", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

    # 9. Empty text outside delimiters
    def test_no_text_outside_delimiters(self) -> None:
        node = TextNode("`hello world`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("hello world", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

    # 10. No delimiters present
    def test_no_delimiters(self) -> None:
        node = TextNode("This is just normal text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("This is just normal text", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    # 11. Empty Text
    def test_empty_text(self) -> None:
        node = TextNode("", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], '**', TextType.CODE)
        answer = []
        self.assertEqual(new_nodes, answer)

    # Testing extract Markdown Images
    def test_markdown_images(self) -> None:
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        output = extract_markdown_images(text)
        self.assertEqual(output, [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")])

    # Testing extract Markdown Links
    def test_markdown_lines(self) -> None:
        text = text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        output = extract_markdown_links(text)
        self.assertEqual(output, [("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")])

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_split_images(self) -> None:
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_link(self) -> None:
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual([
            TextNode("This is text with a link ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" and ", TextType.TEXT),
            TextNode(
                "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
            )], new_nodes)

    def test_split_link_empty_text(self) -> None:
        node = TextNode("", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([], new_nodes)

    def test_split_image_empty_text(self) -> None:
        node = TextNode("", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([], new_nodes)