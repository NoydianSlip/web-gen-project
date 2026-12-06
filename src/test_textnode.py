import unittest
from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    def test_eq_text_type(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

    def test_noteq_text(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a different text node", TextType.BOLD_TEXT)
        self.assertNotEqual(node, node2)

    def test_noteq_type(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.ITALIC_TEXT)
        self.assertNotEqual(node, node2)

    def test_eq_text_type_url(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT, "test url")
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT, "test url")
        self.assertEqual(node, node2)

    def test_noteq_url(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT, "test url")
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT, "different test url")
        self.assertNotEqual(node, node2)

    def test_noteq_url_edge(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT, "test url")
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT, None)
        self.assertNotEqual(node, node2)

    # TEXT TYPE TO HTML TESTS

    def test_plain_text(self):
        node = TextNode("This is a text node", TextType.PLAIN_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold_text(self):
        node = TextNode("This is a bold text node", TextType.BOLD_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold text node")

    def test_italic_text(self):
        node = TextNode("This is an italic text node", TextType.ITALIC_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic text node")

    def test_code_text(self):
        node = TextNode("This is a code text node", TextType.CODE_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code text node")

    def test_link_text(self):
        node = TextNode("This is a link text node", TextType.LINK_TEXT, "webpage.url")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link text node")
        self.assertEqual(html_node.props, {"href": "webpage.url"})

    def test_image_text(self):
        node = TextNode("This is an image text node", TextType.IMAGE_TEXT, "image.url")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "image.url", "alt": "This is an image text node"})

    def test_type_exception(self):
        with self.assertRaises(Exception):
            node = TextNode("This is a text node", TextType.WRONG_TEXT)

    # MAIN

    if __name__ == "__main__":
        unittest.main()