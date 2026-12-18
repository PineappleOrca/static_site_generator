def markdown_to_blocks(markdown: str) -> list[str]:
    final_list = []
    sections = markdown.strip().split("\n\n")
    for section in sections:
        if section.strip():
            final_list.append(section.strip())
    return final_list


markdown = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
print(markdown_to_blocks(markdown))