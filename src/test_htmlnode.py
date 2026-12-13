import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_repr(self) -> None:
        node = HTMLNode(tag="a", props={"href": "https://example.com"})
        my_string = f"HTMLNode({node.tag}, {node.value}, {node.children}, {node.props})"
        self.assertEqual(my_string, node.__repr__())

    def test_htmlnode_tag(self) -> None:
        node = HTMLNode(tag="div")
        assert node.tag == "div"

    def test_htmlnode_value(self) -> None:
        node = HTMLNode(tag="p", value="Hello")
        assert node.value == "Hello"

    def test_htmlnode_children(self) -> None:
        child = HTMLNode(tag="p", value="Hello")
        node = HTMLNode(tag="div", children=[child])
        assert node.children == [child]

    def test_htmlnode_props(self) -> None:
        props = {"class": "container", "id": "main"}
        node = HTMLNode(tag="div", props=props)
        assert node.props == props


    def test_htmlnode_all_arguments(self) -> None:
        node = HTMLNode(
            tag="a",
            value="Click",
            children=[],
            props={"href": "https://example.com"}
        )
        assert node.tag == "a"
        assert node.value == "Click"
        assert node.children == []
        assert node.props == {"href": "https://example.com"}

    def test_child_node_no_prop(self) -> None:
        node = LeafNode(
            tag="p",
            value="This is a paragraph of text.",
        ).to_html()
        self.assertEqual(node, "<p>This is a paragraph of text.</p>")

    def test_child_node_prop(self) -> None:
        node = LeafNode(
            tag="a",
            value="Click me!",
            props={"href": "https://www.google.com"},
        ).to_html()
        self.assertEqual(node, '<a href="https://www.google.com">Click me!</a>')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )


if __name__ == "__main__":
    unittest.main()