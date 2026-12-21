from enum import Enum
import re
from htmlnode import ParentNode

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
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].endswith("```"):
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
    for block in blocks:
        block_type = block_to_block_type(block)
        print(f"Block: {block}, block_type: {block_type}")
        match block_type:
            case BlockType.HEADING:
                node = markdown_to_html_heading(block)
            case BlockType.PARAGRAPH:
                node = markdown_to_html_paragraph(block)
            case BlockType.QUOTE:
                node = markdown_to_html_quote(block)
            case BlockType.OLIST:
                pass
            case BlockType.UOLIST:
                pass
            case BlockType.CODE:
                pass
    return 0

def markdown_to_html_heading(node: str) -> ParentNode:
    node_stripped = node.lstrip('#')
    num_removed_lead = len(node) - len(node_stripped)
    return ParentNode(tag=f"h{num_removed_lead}", value=node_stripped)

def markdown_to_html_quote(node: str) -> ParentNode:
    quote = node.lstrip('> ')
    return ParentNode(tag=f"blockquote", value=quote)

def markdown_to_html_paragraph(node: str) -> ParentNode:

    return ParentNode(tag=f"", value="")

def markdown_to_html_olist(node: str) -> ParentNode:
    pass

def markdown_to_html_uolist(node: str) -> ParentNode:
    pass

def markdown_to_html_code(node: str) -> ParentNode:
    pass

def text_to_children(text: TextNode) -> list[HTMLNode]:
    pass


print(markdown_to_html_heading('##### Some ## Text'))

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
