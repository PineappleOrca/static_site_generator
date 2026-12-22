from textnode import TextNode
import os
import shutil
from pathlib import Path
from generate_page import generate_pages_recursive
import sys

def main() -> None:
    #node = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    #my_var = node.__repr__()
    basepath = sys.argv[1]
    if not basepath:
        basepath = '/'
    source = '/Users/kevin/Documents/Kevin/Programming/git_repos/bootdev/static_site_generator/static'
    destination = '/Users/kevin/Documents/Kevin/Programming/git_repos/bootdev/static_site_generator/docs'
    content_source = '/Users/kevin/Documents/Kevin/Programming/git_repos/bootdev/static_site_generator/content/'
    template_source = '/Users/kevin/Documents/Kevin/Programming/git_repos/bootdev/static_site_generator/template.html'
    target_source = '/Users/kevin/Documents/Kevin/Programming/git_repos/bootdev/static_site_generator/docs/'
    delete_contents(destination)
    copy_contents(destination,[], [source])
    generate_pages_recursive(content_source, template_source, target_source, basepath)
    

def copy_contents(destination: str, visited_files, files_to_visit: list) -> None:
    while files_to_visit:
        source = files_to_visit.pop(0)
        for item in os.listdir(source):
            item_path = os.path.join(source, item)
            destination_path = os.path.join(destination, item)
            if '.DS_Store' in item_path:
                continue
            if item_path in visited_files:
                continue
            if os.path.isfile(item_path):
                shutil.copy2(item_path, destination_path)
                visited_files.append(item_path)
            if os.path.isdir(item_path):
                files_to_visit.append(item_path)
                os.makedirs(destination_path, exist_ok=True)
                copy_contents(destination_path, visited_files, files_to_visit)
                
def delete_contents(destination: str) -> None:
    directory = Path(destination)
    for item in directory.iterdir():
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()


if __name__ == "__main__":
    main()
