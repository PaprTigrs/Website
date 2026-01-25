from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import TextNode, TextType
from inline_markdown import text_to_children, text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED = "unordered"
    ORDERED = "ordered"

def markdown_to_blocks(markdown):
    raw_blocks = markdown.split("\n\n")
    blocks = []
    for block in raw_blocks:
        stripped = block.strip()
        if stripped:
            blocks.append(stripped)
    return blocks

def block_to_block_type(block):
    lines = block.split("\n")

    if lines[0].startswith("#"):
        i = 0
        while i < len(lines[0]) and lines[0][i] == "#":
            i += 1

        if 1 <= i <= 6 and i < len(lines[0]) and lines[0][i] == " ":
            return BlockType.HEADING
    
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    
    if all(line.startswith("> ") or line == ">" for line in lines):
        return BlockType.QUOTE
    
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED
    
    ordered = True
    for idx, line in enumerate(lines, start=1):
        prefix = f"{idx}. "
        if not line.startswith(prefix):
            ordered = False
            break
    if ordered:
        return BlockType.ORDERED
    
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks:
        block_type = block_to_block_type(block)
        
        if block_type == BlockType.HEADING:
            line = block
            level = 0
            while level < len(line) and line[level] == "#":
                level += 1
            text = line[level + 1:]
            children = text_to_children(text)
            node = ParentNode(f"h{level}", children)
            block_nodes.append(node)
            
        elif block_type == BlockType.PARAGRAPH:
            lines = block.split("\n")
            text = " ".join(lines)
            children = text_to_children(text)
            node = ParentNode("p", children)
            block_nodes.append(node)

        elif block_type == BlockType.CODE:
            code_text = block[4:-3]
            text_node = TextNode(code_text, TextType.TEXT)
            code_child = text_node_to_html_node(text_node)
            code_node = ParentNode("code", [code_child])
            node = ParentNode("pre", [code_node])
            block_nodes.append(node)
        
        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            stripped_lines = [line[2:] for line in lines]
            text = "\n".join(stripped_lines)
            children = text_to_children(text)
            node = ParentNode("blockquote", children)
            block_nodes.append(node)
        
        elif block_type == BlockType.UNORDERED:
            lines = block.split("\n")
            stripped_lines = [line[2:] for line in lines]
            li_nodes = []
            for item in stripped_lines:
                children = text_to_children(item)
                li_node = ParentNode("li", children)
                li_nodes.append(li_node)
            node = ParentNode("ul", li_nodes)
            block_nodes.append(node)
        
        elif block_type == BlockType.ORDERED:
            lines = block.split("\n")
            li_nodes = []
            for idx, line in enumerate(lines, start=1):
                prefix = f"{idx}. "
                stripped_line = line[len(prefix):]
                children = text_to_children(stripped_line)
                li_node = ParentNode("li", children)
                li_nodes.append(li_node)
            node = ParentNode("ol", li_nodes)
            block_nodes.append(node)

    return ParentNode("div", block_nodes)
    
def extract_title(markdown):
    for line in markdown.splitlines():
        stripped_line = line.strip()
        if stripped_line.startswith("# "):
            return stripped_line[2:].strip()
    raise Exception("No H1 title found in markdown")

