import unittest
from blocktype import BlockType, block_to_block_type

class TestBlockType(unittest.TestCase):
    
    def test_block_type_paragraph(self):
        block = "This is a paragraph"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_type_heading(self):
        block = "# This is a heading"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.HEADING)

    def test_block_type_code(self):
        block = "```\nThis is a code block\non multiple lines ```"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.CODE)

    def test_block_type_quote(self):
        block = ">This is a quote\n>on multiple lines"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_block_type_unordered_list(self):
        block = "- This is an unordered list\n- on multiple lines"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)

    def test_block_type_ordered_list(self):
        block = "1. This is an ordered list\n2. on multiple lines"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.ORDERED_LIST)

    def test_block_type_uncapped_code(self):
        block = "```\nThis is not a code block\nthat ends with three ticks"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_type_partial_quote(self):
        block = ">This is not a quote\nwith each line\n>lead correctly"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_type_partial_unordered_list(self):
        block = "- This is not an\nunordered list\n- with correct formatting"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_type_partial_ordered_list(self):
        block = "1. This is not a\nordered list\n 2. with correct formatting"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_type_quote_with_space(self):
        block = ">This is a quote\n>on multiple lines\n> with a space in this line"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_block_type_code_on_single_line(self):
        block = "```This is a single line of code, not a code block```"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)