from textnode import TextNode, TextType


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

    
