from textnode import TextNode
import os
import shutil

def main():
    node = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    my_var = node.__repr__()
    return my_var

def copy_contents(source, destination: str) -> None:
    pass

if __name__ == "__main__":
    print(main())
