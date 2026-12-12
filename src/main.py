from textnode import TextNode

def main():
    node = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    my_var = node.__repr__()
    return my_var

if __name__ == "__main__":
    print(main())
