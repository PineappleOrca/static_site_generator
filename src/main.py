from textnode import TextNode
import os
import shutil
from pathlib import Path

def main():
    node = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    my_var = node.__repr__()
    return my_var

def copy_contents(source, destination: str) -> None:
    source_d = Path(source)
    destination_d = Path(destination)
    for item in source_d.iterdir():
        if item.is_dir():
            print("Jello")


def delete_contents(destination: str) -> None:
    directory = Path(destination)
    for item in directory.iterdir():
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()


if __name__ == "__main__":
    print(main())
