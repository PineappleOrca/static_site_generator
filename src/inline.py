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

def extract_markdown_images(text: str) -> list[tuple]:
    matches = re.findall(r"\[(.*?)\]", text)
    links = re.findall(r"\((.*?)\)", text)
    my_list = []
    for i in range(len(matches)):
        my_list.append((matches[i], links[i]))
    return my_list

def extract_markdown_links(text: str) -> list[tuple]:
    matches = re.findall(r"\[(.*?)\]", text)
    links = re.findall(r"\((.*?)\)", text)
    my_list = []
    for i in range(len(matches)):
        my_list.append((matches[i], links[i]))
    return my_list

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    my_list = []
    for node in old_nodes:
        matches = extract_markdown_images(node.text)
        if matches is None:
            my_list.append(node.text)
        else:
            sections = node.text.split(matches[0][0])
            print(sections)

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    pass

node = [TextNode(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.TEXT,
    )]

split_nodes_image(node)