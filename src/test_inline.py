import unittest
from inline import split_nodes_delimiter
from inline import extract_markdown_links
from inline import extract_markdown_images
from inline import split_nodes_image
from inline import split_nodes_link
from inline import text_to_text_nodes
from textnode import TextNode, TextType


class TestInline(unittest.TestCase):

    def test_split_nodes_delimiter_happy_path(self) -> None:
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    def test_delimiter_at_beginning(self) -> None:
        node = TextNode("`code` is here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("code", TextType.CODE),
            TextNode(" is here", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    def test_delimiter_at_end(self) -> None:
        node = TextNode("Here is `code`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("Here is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

    def test_only_delimited_text(self) -> None:
        node = TextNode("`code`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("code", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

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

    def test_bold_delimiter(self) -> None:
        node = TextNode("This is **bold text** here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        answer = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold text", TextType.BOLD),
            TextNode(" here", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    def test_italic_delimiter(self) -> None:
        node = TextNode("This is _italic text_ here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        answer = [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic text", TextType.ITALIC),
            TextNode(" here", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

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

    def test_no_text_outside_delimiters(self) -> None:
        node = TextNode("`hello world`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("hello world", TextType.CODE),
        ]
        self.assertEqual(new_nodes, answer)

    def test_no_delimiters(self) -> None:
        node = TextNode("This is just normal text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        answer = [
            TextNode("This is just normal text", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, answer)

    def test_empty_text(self) -> None:
        node = TextNode("", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], '**', TextType.CODE)
        answer = []
        self.assertEqual(new_nodes, answer)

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

    def test_split_link_at_start(self) -> None:
        node = TextNode(
            "[to boot dev](https://www.boot.dev) is a great place to learn",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" is a great place to learn", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_link_at_end(self) -> None:
        node = TextNode(
            "Learn to code at [to boot dev](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Learn to code at ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ],
            new_nodes,
        )

    def test_split_link_in_middle(self) -> None:
        node = TextNode(
            "Learn to code at [to boot dev](https://www.boot.dev) today",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Learn to code at ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" today", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_link_with_image(self) -> None:
        node = TextNode(
            "This is a link [to boot dev](https://www.boot.dev) and an image ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(
                    " and an image ![image](https://i.imgur.com/zjjcJKZ.png)",
                    TextType.TEXT,
                ),
            ],
            new_nodes,
        )

    def test_split_images_beside_each_other(self) -> None:
        node = TextNode(
            "![one](https://i.imgur.com/1.png)![two](https://i.imgur.com/2.png)![three](https://i.imgur.com/3.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("one", TextType.IMAGE, "https://i.imgur.com/1.png"),
                TextNode("two", TextType.IMAGE, "https://i.imgur.com/2.png"),
                TextNode("three", TextType.IMAGE, "https://i.imgur.com/3.png"),
            ],
            new_nodes,
        )

    def test_split_links_beside_each_other(self) -> None:
        node = TextNode(
            "[one](https://one.com)[two](https://two.com)[three](https://three.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("one", TextType.LINK, "https://one.com"),
                TextNode("two", TextType.LINK, "https://two.com"),
                TextNode("three", TextType.LINK, "https://three.com"),
            ],
            new_nodes,
        )

    def test_split_images_adjacent_with_text_between(self) -> None:
        node = TextNode(
            "start ![one](https://i.imgur.com/1.png) middle ![two](https://i.imgur.com/2.png) end",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("start ", TextType.TEXT),
                TextNode("one", TextType.IMAGE, "https://i.imgur.com/1.png"),
                TextNode(" middle ", TextType.TEXT),
                TextNode("two", TextType.IMAGE, "https://i.imgur.com/2.png"),
                TextNode(" end", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_adjacent_with_text_between(self) -> None:
        node = TextNode(
            "start [one](https://one.com) middle [two](https://two.com) end",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("start ", TextType.TEXT),
                TextNode("one", TextType.LINK, "https://one.com"),
                TextNode(" middle ", TextType.TEXT),
                TextNode("two", TextType.LINK, "https://two.com"),
                TextNode(" end", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_no_images(self) -> None:
        node = TextNode("This is just plain text", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([node], new_nodes)

    def test_split_links_no_links(self) -> None:
        node = TextNode("This is just plain text", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)

    def test_split_nodes_non_text_node(self) -> None:
        node = TextNode("bold text", TextType.BOLD)
        self.assertListEqual([node], split_nodes_image([node]))
        self.assertListEqual([node], split_nodes_link([node]))
        self.assertListEqual([node], split_nodes_delimiter([node], "`", TextType.CODE))

    def test_split_nodes_delimiter_malformed_markdown(self) -> None:
        node = TextNode("This is `unclosed code", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_split_nodes_delimiter_not_found(self) -> None:
        node = TextNode("This text has no delimiter", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual([node], new_nodes)

    def test_split_images_malformed_markdown(self) -> None:
        node = TextNode("This is broken ![image](https://i.imgur.com/zjjcJKZ.png", TextType.TEXT)
        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_links_malformed_markdown(self) -> None:
        node = TextNode("This is broken [link](https://www.boot.dev", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_stray_markdown_markers_stay_plain_text(self) -> None:
        node = TextNode("This has a stray ![ and ]( in it", TextType.TEXT)
        self.assertListEqual([node], split_nodes_image([node]))
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_link_with_multiple_images(self) -> None:
        node = TextNode(
            "start ![one](https://i.imgur.com/1.png) middle ![two](https://i.imgur.com/2.png) then [link](https://www.boot.dev) end",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode(
                    "start ![one](https://i.imgur.com/1.png) middle ![two](https://i.imgur.com/2.png) then ",
                    TextType.TEXT,
                ),
                TextNode("link", TextType.LINK, "https://www.boot.dev"),
                TextNode(" end", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_image_at_start(self) -> None:
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png) is at the start",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" is at the start", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_image_at_end(self) -> None:
        node = TextNode(
            "The image is at the end ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("The image is at the end ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_does_not_find_delimiter_raises(self) -> None:
        from unittest.mock import patch

        node = TextNode("Some markdown text", TextType.TEXT)
        with patch("inline.extract_markdown_images", return_value=[("missing", "https://example.com")]):
            with self.assertRaises(ValueError):
                split_nodes_image([node])
        with patch("inline.extract_markdown_links", return_value=[("missing", "https://example.com")]):
            with self.assertRaises(ValueError):
                split_nodes_link([node])

    # Testing text_to_text_nodes
    def test_text_to_text_nodes_plain_text(self) -> None:
        self.assertListEqual(
            [TextNode("This is just plain text", TextType.TEXT)],
            text_to_text_nodes("This is just plain text"),
        )

    def test_text_to_text_nodes_empty_string(self) -> None:
        self.assertListEqual([], text_to_text_nodes(""))

    def test_text_to_text_nodes_bold(self) -> None:
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold text", TextType.BOLD),
                TextNode(" here", TextType.TEXT),
            ],
            text_to_text_nodes("This is **bold text** here"),
        )

    def test_text_to_text_nodes_italic(self) -> None:
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("italic text", TextType.ITALIC),
                TextNode(" here", TextType.TEXT),
            ],
            text_to_text_nodes("This is _italic text_ here"),
        )

    def test_text_to_text_nodes_code(self) -> None:
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" here", TextType.TEXT),
            ],
            text_to_text_nodes("This is `code` here"),
        )

    def test_text_to_text_nodes_link(self) -> None:
        self.assertListEqual(
            [
                TextNode("Learn to code at ", TextType.TEXT),
                TextNode("boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" today", TextType.TEXT),
            ],
            text_to_text_nodes(
                "Learn to code at [boot dev](https://www.boot.dev) today"
            ),
        )

    def test_text_to_text_nodes_image(self) -> None:
        self.assertListEqual(
            [
                TextNode("Look at this ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" here", TextType.TEXT),
            ],
            text_to_text_nodes(
                "Look at this ![image](https://i.imgur.com/zjjcJKZ.png) here"
            ),
        )

    def test_text_to_text_nodes_all_delimiters(self) -> None:
        text = "This is **bold**, _italic_, `code`, and a [link](https://www.boot.dev)"
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(", ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(", ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(", and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://www.boot.dev"),
            ],
            text_to_text_nodes(text),
        )

    def test_text_to_text_nodes_image_and_link(self) -> None:
        text = "![one](https://i.imgur.com/1.png) and [two](https://two.com)"
        self.assertListEqual(
            [
                TextNode("one", TextType.IMAGE, "https://i.imgur.com/1.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("two", TextType.LINK, "https://two.com"),
            ],
            text_to_text_nodes(text),
        )

    def test_text_to_text_nodes_adjacent_images_and_links(self) -> None:
        text = "![one](https://i.imgur.com/1.png)![two](https://i.imgur.com/2.png)[three](https://three.com)"
        self.assertListEqual(
            [
                TextNode("one", TextType.IMAGE, "https://i.imgur.com/1.png"),
                TextNode("two", TextType.IMAGE, "https://i.imgur.com/2.png"),
                TextNode("three", TextType.LINK, "https://three.com"),
            ],
            text_to_text_nodes(text),
        )

    def test_text_to_text_nodes_multiple_of_same_delimiter(self) -> None:
        self.assertListEqual(
            [
                TextNode("one", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("two", TextType.BOLD),
            ],
            text_to_text_nodes("**one** and **two**"),
        )

    def test_text_to_text_nodes_delimiter_at_start_and_end(self) -> None:
        self.assertListEqual(
            [
                TextNode("start", TextType.BOLD),
                TextNode(" middle ", TextType.TEXT),
                TextNode("end", TextType.ITALIC),
            ],
            text_to_text_nodes("**start** middle _end_"),
        )

    def test_text_to_text_nodes_underscore_in_link_url(self) -> None:
        # The link is split out before italics are parsed, so an underscore
        # in the URL must not be treated as an italic delimiter.
        self.assertListEqual(
            [
                TextNode("link", TextType.LINK, "https://www.boot.dev/under_score"),
            ],
            text_to_text_nodes("[link](https://www.boot.dev/under_score)"),
        )

    def test_text_to_text_nodes_bold_inside_code_stays_code(self) -> None:
        # Code is split before bold, so ** inside a code span is literal text.
        self.assertListEqual(
            [
                TextNode("text with ", TextType.TEXT),
                TextNode("code **not bold**", TextType.CODE),
                TextNode(" here", TextType.TEXT),
            ],
            text_to_text_nodes("text with `code **not bold**` here"),
        )

    def test_text_to_text_nodes_italic_inside_bold_stays_bold(self) -> None:
        # Bold is split before italic, so _ inside a bold span is left as-is.
        self.assertListEqual(
            [
                TextNode("bold with _italic_ inside", TextType.BOLD),
            ],
            text_to_text_nodes("**bold with _italic_ inside**"),
        )

    def test_text_to_text_nodes_unclosed_delimiter_raises(self) -> None:
        with self.assertRaises(Exception):
            text_to_text_nodes("This is `unclosed code")
