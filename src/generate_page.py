from block_markdown import markdown_to_html_node
import os
from pathlib import Path

def extract_title(markdown: str) -> str:
    items = markdown.split('\n')
    for line in items:
        level = len(line) - len(line.lstrip('#'))
        if level == 1:
            heading = line.lstrip('#')
            if len(heading) == len(heading.strip()):
                continue
            return heading.strip()
    raise Exception('The Title is missing from the markdown!')

def generate_page(from_path, template_path, dest_path, basepath: str) -> None:
    with open(from_path, 'r') as file:
        from_md = file.read()
    with open(template_path, 'r') as file:
        from_template = file.read()
    md_html_node = markdown_to_html_node(from_md)
    md_html = md_html_node.to_html()
    title = extract_title(from_md)   
    html = from_template.replace('{{ Title }}', title)
    html = html.replace('{{ Content }}', md_html)
    html = html.replace('href="/', 'href="{basepath}')
    html = html.replace('src="/', 'src="{basepath}')
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as file:
        file.write(html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath: str) -> None:
    for entry in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, entry)
        if os.path.isdir(from_path):
            generate_pages_recursive(from_path, template_path, os.path.join(dest_dir_path, entry), basepath)
        elif os.path.isfile(from_path) and entry.endswith('.md'):
            dest_path = os.path.join(dest_dir_path, entry[:-3] + '.html')
            generate_page(from_path, template_path, dest_path, basepath)
