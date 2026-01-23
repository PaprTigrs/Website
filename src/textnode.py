from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url
    
    def __eq__(self, other):
        if (
            self.text == other.text and
            self.text_type == other.text_type and
            self.url == other.url
        ):
                    return True
        return False
    
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
    
def text_node_to_html_node(text_node):
    t = text_node.text_type
    if t == TextType.TEXT:
        return LeafNode(None, text_node.text)
    if t == TextType.BOLD:
        return LeafNode("b", text_node.text)
    if t == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    if t == TextType.CODE:
        return LeafNode("code", text_node.text)
    if t == TextType.LINK:
        return LeafNode("a", text_node.text, props={"href": text_node.url})
    if t == TextType.IMAGE:
        return LeafNode("img", "", props={"src": text_node.url, "alt": text_node.text})

    raise Exception(f"Invalid type: {t}")

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(f"Invalid: unmatched {delimiter}")
        
        temp = []
        for i, part in enumerate(parts):
            if i % 2 == 0:
                if part:
                    temp.append(TextNode(part, TextType.TEXT))
            else:
                if part:
                    temp.append(TextNode(part, text_type))
        new_nodes.extend(temp)
    return new_nodes