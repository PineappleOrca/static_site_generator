class HTMLNode:
    def __init__(self, tag: str = None, value: str = None, children: list[HTMLNode] = None, props: dict[str, str] = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        my_string = ""
        if not self.props:
            return ""
        for key in self.props:
            my_string += f' {key}="{self.props[key]}"'
        return my_string

    def __repr__(self) -> None:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict[str, str] = None) -> None:
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.value is None:
            raise ValueError
        if not self.tag:
            return self.value
        props_html = self.props_to_html()
        if self.tag in ("img", "br", "hr", "input", "meta", "link"):
            return f"<{self.tag}{props_html}>"
        return f"<{self.tag}{props_html}>{self.value}</{self.tag}>"

    def __repr__(self) -> None:
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[HTMLNode], props: dict[str, str] = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("There is a missing tag from the tags, please pass in a tag!")
        if not self.children:
            raise ValueError("Children nodes have to be defined for a ParentNode, please pass a list of children!")
        construct = ""
        for child in self.children:
            construct += child.to_html()
        html_string = f"<{self.tag}>" + construct + f"</{self.tag}>"
        return html_string
 




    
    