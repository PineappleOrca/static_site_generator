import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_repr(self):
        node = HTMLNode(tag="a", props={"href": "https://example.com"})
        my_string = f"HTMLNode({node.tag}, {node.value}, {node.children}, {node.props})"
        self.assertEqual(my_string, node.__repr__())

    def test_htmlnode_tag(self):
        node = HTMLNode(tag="div")
        assert node.tag == "div"

    def test_htmlnode_value(self):
        node = HTMLNode(tag="p", value="Hello")
        assert node.value == "Hello"

    def test_htmlnode_children(self):
        child = HTMLNode(tag="p", value="Hello")
        node = HTMLNode(tag="div", children=[child])
        assert node.children == [child]

    def test_htmlnode_props(self):
        props = {"class": "container", "id": "main"}
        node = HTMLNode(tag="div", props=props)
        assert node.props == props


    def test_htmlnode_all_arguments(self):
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


if __name__ == "__main__":
    unittest.main()