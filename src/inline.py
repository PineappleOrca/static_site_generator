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
#print(extract_markdown_images(text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
#))

print(extract_markdown_links(text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
))