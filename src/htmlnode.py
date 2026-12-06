
class HTMLNode:
    def __init__(self, tag: str = None, value: str = None,
                children: list = None, props: dict = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if not self.props:
            return ""
        
        result = ""
        for key, value in self.props.items():
            result += (f' {key}="{value}"')
        return result

    def __repr__(self):
        return (f"{self.tag}, {self.value}, {self.children}, {self.props}")

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict = None):
        super().__init__(tag, value, children = None, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError
        
        if not self.tag:
            return f"{self.value}"

        return (f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>")

    def __repr__(self):
        return (f"{self.tag}, {self.value}, {self.props}")

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list, props: dict = None):
        super().__init__(tag, value = None, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError("tag not found")

        if not self.children:
            raise ValueError("children not found")

        result = ""
        for child in self.children:
            result += f"{child.to_html()}"
                
        return (f"<{self.tag}{self.props_to_html()}>{result}</{self.tag}>")