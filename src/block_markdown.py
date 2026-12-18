from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = 'paragraph'
    HEADING = 'heading'
    CODE = 'code'
    QUOTE = 'quote'
    UOLIST = 'unordered_list'
    OLIST = 'ordered_list'

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    return [block.strip() for block in blocks if block.strip() != ""]

def block_to_block_type(markdown: str) -> BlockType:
    if (markdown.startswith('#')) and (1 <= markdown.count('#') <= 6) and (" " in markdown) and (len(markdown.strip('#').strip(' ')) > 0): 
        return BlockType.HEADING
    elif markdown.startswith('```') and markdown.endswith('```'):
        return BlockType.CODE
    elif markdown.startswith('>') and (len(markdown.strip('>')) > 0):
        return BlockType.QUOTE
    elif markdown.startswith('- '):
        return BlockType.UOLIST
    elif re.match(r'\d+\.', markdown):
        return BlockType.OLIST
    else:
        return BlockType.PARAGRAPH