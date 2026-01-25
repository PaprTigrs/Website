from textnode import TextNode, TextType, text_node_to_html_node
from regex import extract_markdown_images, extract_markdown_links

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

def split_nodes_image(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        matches = extract_markdown_images(text)

        if not matches:
            new_nodes.append(node)
            continue

        pos = 0
        for alt, url in matches:
            full = f"![{alt}]({url})"
            start = text.find(full, pos)
            if start == -1:
                continue

            end = start + len(full)
            before = text[pos:start]
            
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))

            new_nodes.append(TextNode(alt, TextType.IMAGE, url))

            pos = end

        after = text[pos:]
        if after:
            new_nodes.append(TextNode(after, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        matches = extract_markdown_links(text)

        if not matches:
            new_nodes.append(node)
            continue

        pos = 0
        for anchor, url in matches:
            full = f"[{anchor}]({url})"
            start = text.find(full, pos)
            if start == -1:
                continue
            end = start + len(full)
            before = text[pos:start]

            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))

            new_nodes.append(TextNode(anchor, TextType.LINK, url))

            pos = end

        after = text[pos:]
        if after:
            new_nodes.append(TextNode(after, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]

    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)

    return nodes

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for node in text_nodes:
        html_node = text_node_to_html_node(node)
        html_nodes.append(html_node)
    return html_nodes
