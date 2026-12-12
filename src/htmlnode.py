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
            my_string += f"{key}={self.props[key]} "
        return my_string

    def __repr__(self) -> None:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
