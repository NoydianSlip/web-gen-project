import unittest
from markdown_to_html import markdown_to_html_node

class MarkdownToHTML(unittest.TestCase):

    def test_paragraphs(self):
        md = "This is a paragraph\non multiple lines\nto be tested"
        node = markdown_to_html_node(md)
        result = node.to_html()
        self.assertEqual(result, "<div><p>This is a paragraph on multiple lines to be tested</p></div>")

    def test_headings(self):
        md = "#### This is a heading"
        node = markdown_to_html_node(md)
        result = node.to_html()
        self.assertEqual(result, "<div><h4>This is a heading</h4></div>")

    def test_quotes(self):
        md = "> This is a quote\n> on multiple lines\n> to be tested"
        node = markdown_to_html_node(md)
        result = node.to_html()
        self.assertEqual(result, "<div><blockquote>This is a quote on multiple lines to be tested</blockquote></div>")

    def test_unordered_list(self):
        md = "- This is an unordered list\n- with some **bold** text\n- and some _italic_ text"
        node = markdown_to_html_node(md)
        result = node.to_html()
        self.assertEqual(result, "<div><ul><li>This is an unordered list</li><li>with some <b>bold</b> text</li><li>and some <i>italic</i> text</li></ul></div>")

    def test_ordered_list(self):
        md = "1. This is an ordered list\n2. with some **bold** text\n3. and some _italic_ text"
        node = markdown_to_html_node(md)
        result = node.to_html()
        self.assertEqual(result, "<div><ol><li>This is an ordered list</li><li>with some <b>bold</b> text</li><li>and some <i>italic</i> text</li></ol></div>")

    def test_codeblock(self):
        md = """
```
This is a code block
with **bold** text
and _italic_ text
```
"""
        node = markdown_to_html_node(md)
        result = node.to_html()
        self.assertEqual(result, "<div><pre><code>This is a code block\nwith **bold** text\nand _italic_ text\n</code></pre></div>")