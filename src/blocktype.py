from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unorder_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block: str):
    split_block = block.split("\n")

    if split_block[0].startswith(('# ', '## ', '### ', '#### ', '##### ', '###### ')):
            return BlockType.HEADING

    if len(split_block) > 1 and split_block[0].startswith("```") and split_block[-1].endswith("```"):
        return BlockType.CODE

    if split_block[0].startswith(">"):
        for line in split_block:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE

    
    if split_block[0].startswith("- "):
        for line in split_block:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH    
        return BlockType.UNORDERED_LIST
        
    x = 1
    if split_block[0].startswith(f"{x}. "):
        for line in split_block:
            if not line.startswith(f"{x}. "):
                 return BlockType.PARAGRAPH
            x += 1
        return BlockType.ORDERED_LIST

    else:
        return BlockType.PARAGRAPH