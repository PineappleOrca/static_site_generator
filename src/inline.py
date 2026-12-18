from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    final_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            final_list.append(node)
            continue
        if node.text.count(delimiter) % 2 != 0:
            raise Exception("Not valid Markdown!")
        parts = node.text.split(delimiter)
        for idx, part in enumerate(parts):
            if part == "":
                continue
            if idx % 2 == 1:
                final_list.append(TextNode(part, text_type))
            else:
                final_list.append(TextNode(part, TextType.TEXT))
    return final_list      

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    my_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            my_list.append(node)
            continue
        if node.text == "":
            continue
        remaining_text = node.text
        images = extract_markdown_images(node.text)
        for image in images:
            alt, url = image
            parts = remaining_text.split(f"![{alt}]({url})", 1)
            if len(parts) != 2:
                raise ValueError("Malformed markdown: could not split image")
            if len(parts[0]) > 0:
                my_list.append(TextNode(parts[0], TextType.TEXT))
            my_list.append(TextNode(alt, TextType.IMAGE, url))
            remaining_text = parts[1]
        if len(remaining_text) > 0:
            my_list.append(TextNode(remaining_text, TextType.TEXT))
    return my_list
            

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    my_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            my_list.append(node)
            continue
        if node.text == "":
            continue
        remaining_text = node.text
        links = extract_markdown_links(node.text)
        for link in links:
            alt, url = link
            parts = remaining_text.split(f"[{alt}]({url})", 1)
            if len(parts) != 2:
                raise ValueError("Malformed markdown: could not split link")
            if len(parts[0]) > 0:
                my_list.append(TextNode(parts[0], TextType.TEXT))
            my_list.append(TextNode(alt, TextType.LINK, url))
            remaining_text = parts[1]
        if len(remaining_text) > 0:
            my_list.append(TextNode(remaining_text, TextType.TEXT))
    return my_list    

def text_to_text_nodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    return nodes