from htmlnode import ParentNode
from blocktype import BlockType, block_to_block_type
from delimiter import markdown_to_blocks, text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node

def markdown_to_html_node(markdown):
    split_blocks = markdown_to_blocks(markdown)
    result_list = []
    for block in split_blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            trimmed_block = block.replace("\n", " ")
            child_nodes = text_to_children(trimmed_block)
            result_list.append(ParentNode("p", child_nodes))

        if block_type == BlockType.HEADING:
            hash_count = 0
            for char in block:
                if char == "#":
                    hash_count += 1
                else:
                    break
            trimmed_block = block[hash_count + 1:]
            child_nodes = text_to_children(trimmed_block)
            result_list.append(ParentNode((f"h{hash_count}"), child_nodes))

        if block_type == BlockType.CODE:
            stripped_block = block[3:-3]
            trimmed_block = stripped_block.lstrip("\n")
            node = TextNode(trimmed_block, TextType.PLAIN_TEXT)
            new_node = text_node_to_html_node(node)
            code_wrapped_node = ParentNode("code", [new_node])
            pre_wrapped_node = ParentNode("pre", [code_wrapped_node])
            result_list.append(pre_wrapped_node)

        if block_type == BlockType.QUOTE:
            line_block = block.splitlines()
            cleaned_lines = []
            for line in line_block:
                if line.startswith(">"):
                    new_line = line[2:]
                    cleaned_lines.append(new_line.strip())
            trimmed_block = " ".join(cleaned_lines)
            child_nodes = text_to_children(trimmed_block)
            result_list.append(ParentNode("blockquote", child_nodes))

        if block_type == BlockType.UNORDERED_LIST:
            line_block = block.splitlines()
            child_list = []
            for line in line_block:
                new_line = line[2:]
                children = text_to_children(new_line)
                group_children = ParentNode("li", children)
                child_list.append(group_children)
            result_list.append(ParentNode("ul", child_list))

        if block_type == BlockType.ORDERED_LIST:
            line_block = block.splitlines()
            child_list = []
            for line in line_block:
                index = line.find(". ")
                new_line = line[index + 2:]
                children = text_to_children(new_line)
                group_children = ParentNode("li", children)
                child_list.append(group_children)
            result_list.append(ParentNode("ol", child_list))
        
    return ParentNode("div", result_list)

def text_to_children(text: str) -> list:
    children_nodes = []
    text_nodes = text_to_textnodes(text)
    for node in text_nodes:
        children_nodes.append(text_node_to_html_node(node))
    return children_nodes