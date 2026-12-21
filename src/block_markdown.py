from enum import Enum
import re
import textwrap
from htmlnode import HTMLNode, LeafNode, ParentNode
from inline import text_to_text_nodes
from textnode import text_node_to_html_node

class BlockType(Enum):
    PARAGRAPH = 'paragraph'
    HEADING = 'heading'
    CODE = 'code'
    QUOTE = 'quote'
    UOLIST = 'unordered_list'
    OLIST = 'ordered_list'

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    return [block.strip() for block in blocks if block.strip() != ""]

def block_to_block_type(markdown: str) -> BlockType:
    lines = markdown.split("\n")
    if re.match(r"^#{1,6} .*\S", markdown):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].strip() == "```" and lines[-1].strip() == "```":
        return BlockType.CODE
    if all(line.startswith(">") for line in lines) and any(line[1:].strip() for line in lines):
        return BlockType.QUOTE
    if all(line.startswith("- ") for line in lines):
        return BlockType.UOLIST
    if all(line.startswith(f"{i}. ") for i, line in enumerate(lines, start=1)):
        return BlockType.OLIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.HEADING:
                node = markdown_to_html_heading(block)
            case BlockType.PARAGRAPH:
                node = markdown_to_html_paragraph(block)
            case BlockType.QUOTE:
                node = markdown_to_html_quote(block)
            case BlockType.OLIST:
                node = markdown_to_html_olist(block)
            case BlockType.UOLIST:
                node = markdown_to_html_uolist(block)
            case BlockType.CODE:
                node = markdown_to_html_code(block)
            case _:
                raise ValueError(f"Unknown block type: {block_type}")
        children.append(node)
    return ParentNode(tag="div", children=children)

def markdown_to_html_heading(node: str) -> ParentNode:
    level = len(node) - len(node.lstrip('#'))
    text = node[level:].strip()
    return ParentNode(tag=f"h{level}", children=text_to_children(text))

def markdown_to_html_quote(node: str) -> ParentNode:
    parts = (line.lstrip('>').strip() for line in node.split("\n"))
    quote = " ".join(part for part in parts if part)
    return ParentNode(tag="blockquote", children=text_to_children(quote))

def markdown_to_html_paragraph(node: str) -> ParentNode:
    text = " ".join(line.strip() for line in node.split("\n"))
    return ParentNode(tag="p", children=text_to_children(text))

def markdown_to_html_olist(node: str) -> ParentNode:
    items = []
    for line in node.split("\n"):
        text = re.sub(r"^\d+\.\s*", "", line)
        items.append(ParentNode(tag="li", children=text_to_children(text)))
    return ParentNode(tag="ol", children=items)

def markdown_to_html_uolist(node: str) -> ParentNode:
    items = []
    for line in node.split("\n"):
        text = line[2:].strip()
        items.append(ParentNode(tag="li", children=text_to_children(text)))
    return ParentNode(tag="ul", children=items)

def markdown_to_html_code(node: str) -> ParentNode:
    lines = node[3:-3].split("\n")
    while lines and lines[0].strip() == "":
        lines.pop(0)
    while lines and lines[-1].strip() == "":
        lines.pop()
    text = textwrap.dedent("\n".join(lines))
    if text:
        text += "\n"
    code = ParentNode(tag="code", children=[LeafNode(tag=None, value=text)])
    return ParentNode(tag="pre", children=[code])

def text_to_children(text: str) -> list[HTMLNode]:
    return [text_node_to_html_node(node) for node in text_to_text_nodes(text)]

md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
#markdown_to_html_node(md)

#Quote blocks should be surrounded by a <blockquote> tag.

#Unordered list blocks should be surrounded by a <ul> tag, and each list item should be surrounded by a <li> tag.

#Ordered list blocks should be surrounded by a <ol> tag, and each list item should be surrounded by a <li> tag.

#Code blocks should be surrounded by a <code> tag nested inside a <pre> tag.

#Headings should be surrounded by a <h1> to <h6> tag, depending on the number of # characters.

#Paragraphs should be surrounded by a <p> tag. I removed the newlines and replaced them with spaces.
