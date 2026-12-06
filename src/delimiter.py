from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type is not TextType.PLAIN_TEXT:
            new_nodes.append(node)
            continue

        split_node = node.text.split(delimiter)

        if len(split_node) % 2 == 0:
            raise Exception("invalid markdown syntax")

        for n, w in enumerate(split_node):
            if not w:
                continue

            if n % 2 != 0:
                new_node = TextNode(w, text_type)
                new_nodes.append(new_node)

            else:
                new_node = TextNode(w, TextType.PLAIN_TEXT)
                new_nodes.append(new_node)

    return new_nodes

def extract_markdown_images(text) -> list:
    return (re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text))  

def extract_markdown_links(text) -> list:
    return (re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text))

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT:
            new_nodes.append(node)
            continue

        if node.text == "":
            continue

        images = extract_markdown_images(node.text)

        if not images:
            new_nodes.append(node)
            continue

        remaining = node.text
        for alt, url in images:
            sections = remaining.split(f"![{alt}]({url})", 1)
            if sections[0] != "":
                first_node = TextNode(sections[0], TextType.PLAIN_TEXT)
                new_nodes.append(first_node)
                
            second_node = TextNode(alt, TextType.IMAGE_TEXT, url)
            remaining = sections[1]
            new_nodes.append(second_node)

        if remaining != "":
            last_node = TextNode(remaining, TextType.PLAIN_TEXT)
            new_nodes.append(last_node)

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    
    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT:
            new_nodes.append(node)
            continue
    
        if node.text == "":
            continue
    
        links = extract_markdown_links(node.text)
    
        if not links:
            new_nodes.append(node)
            continue
    
        remaining = node.text
        for alt, url in links:
            sections = remaining.split(f"[{alt}]({url})", 1)

            if sections[0] != "":
                first_node = TextNode(sections[0], TextType.PLAIN_TEXT)
                new_nodes.append(first_node)

            second_node = TextNode(alt, TextType.LINK_TEXT, url)
            remaining = sections[1]
            new_nodes.append(second_node)
    
        if remaining != "":
            last_node = TextNode(remaining, TextType.PLAIN_TEXT)
            new_nodes.append(last_node)
    
    return new_nodes

def text_to_textnodes(text:str) -> list:
    nodes = [TextNode(text, TextType.PLAIN_TEXT)]
    nodes = (split_nodes_delimiter(nodes, "**", TextType.BOLD_TEXT))
    nodes = (split_nodes_delimiter(nodes, "_", TextType.ITALIC_TEXT))
    nodes = (split_nodes_delimiter(nodes, "`", TextType.CODE_TEXT))
    nodes = (split_nodes_image(nodes))
    nodes = (split_nodes_link(nodes))

    return nodes

def markdown_to_blocks(markdown: str) -> list:
    block_list = []
    split_blocks = markdown.split("\n\n")

    for block in split_blocks:
        stripped_block = block.strip()
        if stripped_block == "":
            continue

        else:
            block_list.append(stripped_block)

    return block_list