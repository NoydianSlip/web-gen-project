import unittest
from textnode import TextNode, TextType
from delimiter import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes, markdown_to_blocks

class TestDelimiter(unittest.TestCase):

    # SPLIT NODES TESTS

    def test_delimiter_bold(self):
        start_node = TextNode("This is text with a **bold phrase** in the middle", TextType.PLAIN_TEXT)
        result_list = split_nodes_delimiter([start_node], "**", TextType.BOLD_TEXT)
        self.assertEqual(result_list, [
                                        TextNode("This is text with a ", TextType.PLAIN_TEXT),
                                        TextNode("bold phrase", TextType.BOLD_TEXT),
                                        TextNode(" in the middle", TextType.PLAIN_TEXT)
                                        ])

    def test_delimiter_italic(self):
        start_node = TextNode("This is text with an _italic phrase_ in the middle", TextType.PLAIN_TEXT)
        result_list = split_nodes_delimiter([start_node], "_", TextType.ITALIC_TEXT)
        self.assertEqual(result_list, [
                                        TextNode("This is text with an ", TextType.PLAIN_TEXT),
                                        TextNode("italic phrase", TextType.ITALIC_TEXT),
                                        TextNode(" in the middle", TextType.PLAIN_TEXT)
                                        ])

    def test_delimiter_code(self):
        start_node = TextNode("This is text with a `code phrase` in the middle", TextType.PLAIN_TEXT)
        result_list = split_nodes_delimiter([start_node], "`", TextType.CODE_TEXT)
        self.assertEqual(result_list, [
                                        TextNode("This is text with a ", TextType.PLAIN_TEXT),
                                        TextNode("code phrase", TextType.CODE_TEXT),
                                        TextNode(" in the middle", TextType.PLAIN_TEXT)
                                        ])

    def test_delimiter_non_matching_text_type(self):
        start_nodes = [TextNode("This is text with a **bold phrase** in the middle", TextType.PLAIN_TEXT),
                       TextNode("This text is **bold** already", TextType.BOLD_TEXT)]
        result_list = split_nodes_delimiter(start_nodes, "**", TextType.BOLD_TEXT)
        self.assertEqual(result_list, [
                                        TextNode("This is text with a ", TextType.PLAIN_TEXT),
                                        TextNode("bold phrase", TextType.BOLD_TEXT),
                                        TextNode(" in the middle", TextType.PLAIN_TEXT),
                                        TextNode("This text is **bold** already", TextType.BOLD_TEXT)
                                        ])

    def test_delimiter_at_start(self):
        start_node = TextNode("**bold** and sassy bbq sauce is here", TextType.PLAIN_TEXT)
        result_list = split_nodes_delimiter([start_node], "**", TextType.BOLD_TEXT)
        self.assertEqual(result_list, [
                                        TextNode("bold", TextType.BOLD_TEXT),
                                        TextNode(" and sassy bbq sauce is here", TextType.PLAIN_TEXT)
                                        ])

    def test_delimiter_at_end(self):
        start_node = TextNode("This bbq sauce is sassy and **bold**", TextType.PLAIN_TEXT)
        result_list = split_nodes_delimiter([start_node], "**", TextType.BOLD_TEXT)
        self.assertEqual(result_list, [
                                        TextNode("This bbq sauce is sassy and ", TextType.PLAIN_TEXT),
                                        TextNode("bold", TextType.BOLD_TEXT)
                                        ])

    def test_delimiter_multiples(self):
        start_node = TextNode("This text has the first **bold** word, and this text has the second **bold** word", TextType.PLAIN_TEXT)
        result_list = split_nodes_delimiter([start_node], "**", TextType.BOLD_TEXT)
        self.assertEqual(result_list, [
                                        TextNode("This text has the first ", TextType.PLAIN_TEXT),
                                        TextNode("bold", TextType.BOLD_TEXT),
                                        TextNode(" word, and this text has the second ", TextType.PLAIN_TEXT),
                                        TextNode("bold", TextType.BOLD_TEXT),
                                        TextNode(" word", TextType.PLAIN_TEXT)
                                        ])

    def test_delimiter_exception(self):
        start_node = TextNode("This is a node with a **syntax error in it", TextType.PLAIN_TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([start_node], "**", TextType.BOLD_TEXT)

    # REGEX TESTS

    def test_extract_markdown_images(self):
        matches = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
        self.assertEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links("This is text with a link [to boot dev](https://www.boot.dev)")
        self.assertEqual([("to boot dev", "https://www.boot.dev")], matches)

    def test_extract_multiple_markdown_images(self):
        matches = extract_markdown_images("This is text with two images: ![image #1](https://i.imgur.com/abc123.png), and ![image #2](https://i.imgur.com/def456.jpg)")
        self.assertEqual([("image #1", "https://i.imgur.com/abc123.png"), ("image #2", "https://i.imgur.com/def456.jpg")], matches)

    def test_extract_multiple_markdown_links(self):
        matches = extract_markdown_links("This is text with two links: [website #1](https://www.website.com), and [website #2](https://www.website.net)")
        self.assertEqual([("website #1", "https://www.website.com"), ("website #2", "https://www.website.net")], matches)

    def test_extract_empty_image_string(self):
        matches = extract_markdown_images("")
        self.assertEqual([], matches)

    def test_extract_empty_link_stirng(self):
        matches = extract_markdown_links("")
        self.assertEqual([], matches)

    def test_extract_image_with_link(self):
        matches = extract_markdown_images("This is text with an ![image](https://i.imgur.com/123abc.png) and a [link](https://www.website.com")
        self.assertEqual([("image", "https://i.imgur.com/123abc.png")], matches)

    def test_extract_link_with_image(self):
        matches = extract_markdown_links("This is text with an ![image](https://i.imgur.com/123abc.png) and a [link](https://www.website.com)")
        self.assertEqual([("link", "https://www.website.com")], matches)

    # SPLIT IMAGE NODES TESTS

    def test_split_images(self):
        node = TextNode("This is text with an ![image](https://i.imgur.com/123abc.png) and another ![image](https://i.imgur.com/456def.jpg)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
                            [
                                TextNode("This is text with an ", TextType.PLAIN_TEXT),
                                TextNode("image", TextType.IMAGE_TEXT, "https://i.imgur.com/123abc.png"),
                                TextNode(" and another ", TextType.PLAIN_TEXT),
                                TextNode("image", TextType.IMAGE_TEXT, "https://i.imgur.com/456def.jpg")
                            ],
                            new_nodes
                            )

    def test_no_images(self):
        node = TextNode("This is text with no images in it", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_image([node])
        self.assertEqual([node], new_nodes)

    def test_images_only(self):
        node = TextNode("![image](https://i.imgur.com/123abc.png)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_image([node])
        self.assertEqual([TextNode("image", TextType.IMAGE_TEXT, "https://i.imgur.com/123abc.png")], new_nodes)

    def test_image_at_start(self):
        node = TextNode("![image](https://i.imgur.com/123abc.png) is text with an image at the beginning", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_image([node])
        self.assertEqual(
                        [
                            TextNode("image", TextType.IMAGE_TEXT, "https://i.imgur.com/123abc.png"),
                            TextNode(" is text with an image at the beginning", TextType.PLAIN_TEXT)
                        ],
                        new_nodes
                        )

    def test_image_at_end(self):
        node = TextNode("This is text with an image at the end, ![image](https://i.imgur.com/123abc.png)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_image([node])
        self.assertEqual(
                        [
                            TextNode("This is text with an image at the end, ", TextType.PLAIN_TEXT),
                            TextNode("image", TextType.IMAGE_TEXT, "https://i.imgur.com/123abc.png")
                        ],
                        new_nodes
                        )

    def test_back_to_back_images(self):
        node = TextNode("This text has two images: ![image #1](https://i.imgur.com/123abc.png)![image #2](https://i.imgur.com/456def.jpg)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_image([node])
        self.assertEqual(
                        [
                            TextNode("This text has two images: ", TextType.PLAIN_TEXT),
                            TextNode("image #1", TextType.IMAGE_TEXT, "https://i.imgur.com/123abc.png"),
                            TextNode("image #2", TextType.IMAGE_TEXT, "https://i.imgur.com/456def.jpg")
                        ],
                        new_nodes
                        )

    def test_multiple_nodes_input_images(self):
        nodes = (
                TextNode("This is a plain text node with an ![image](https://i.imgur.com/123abc.png)", TextType.PLAIN_TEXT),
                TextNode("This is a bold text node", TextType.BOLD_TEXT)
                )
        new_nodes = split_nodes_image(nodes)
        self.assertListEqual(
                            [
                                TextNode("This is a plain text node with an ", TextType.PLAIN_TEXT),
                                TextNode("image", TextType.IMAGE_TEXT, "https://i.imgur.com/123abc.png"),
                                TextNode("This is a bold text node", TextType.BOLD_TEXT)
                            ],
                            new_nodes
                            )

    def test_link_no_image(self):
        node = TextNode("This text only has a [link](https://www.website.com)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_image([node])
        self.assertEqual([TextNode("This text only has a [link](https://www.website.com)", TextType.PLAIN_TEXT)], new_nodes)

    # SPLIT LINK NODES TESTS

    def test_split_links(self):
        node = TextNode("This is text with a [link](https://www.website.com) and another [link](https://www.website.net)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
                            [
                                TextNode("This is text with a ", TextType.PLAIN_TEXT),
                                TextNode("link", TextType.LINK_TEXT, "https://www.website.com"),
                                TextNode(" and another ", TextType.PLAIN_TEXT),
                                TextNode("link", TextType.LINK_TEXT, "https://www.website.net")
                            ],
                            new_nodes
                            )

    def test_no_links(self):
        node = TextNode("This is text with no links in it", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual([node], new_nodes)

    def test_links_only(self):
        node = TextNode("[link](https://www.website.com)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual([TextNode("link", TextType.LINK_TEXT, "https://www.website.com")], new_nodes)

    def test_link_at_start(self):
        node = TextNode("[link](https://www.website.com) is text with a link at the beginning", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual(
                        [
                            TextNode("link", TextType.LINK_TEXT, "https://www.website.com"),
                            TextNode(" is text with a link at the beginning", TextType.PLAIN_TEXT)
                        ],
                        new_nodes
                        )

    def test_link_at_end(self):
        node = TextNode("This is text with a link at the end, [link](https://www.website.com)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual(
                        [
                            TextNode("This is text with a link at the end, ", TextType.PLAIN_TEXT),
                            TextNode("link", TextType.LINK_TEXT, "https://www.website.com")
                        ],
                        new_nodes
                        )

    def test_back_to_back_links(self):
        node = TextNode("This text has two links: [link #1](https://www.website.com)[link #2](https://www.website.net)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual(
                        [
                            TextNode("This text has two links: ", TextType.PLAIN_TEXT),
                            TextNode("link #1", TextType.LINK_TEXT, "https://www.website.com"),
                            TextNode("link #2", TextType.LINK_TEXT, "https://www.website.net")
                        ],
                        new_nodes
                        )

    def test_multiple_nodes_input_links(self):
        nodes = (
                TextNode("This is a plain text node with a [link](https://www.website.com)", TextType.PLAIN_TEXT),
                TextNode("This is a bold text node", TextType.BOLD_TEXT)
                )
        new_nodes = split_nodes_link(nodes)
        self.assertListEqual(
                            [
                                TextNode("This is a plain text node with a ", TextType.PLAIN_TEXT),
                                TextNode("link", TextType.LINK_TEXT, "https://www.website.com"),
                                TextNode("This is a bold text node", TextType.BOLD_TEXT)
                            ],
                            new_nodes
                            )

    def test_image_no_link(self):
        node = TextNode("This text only has an ![image](https://i.imgur.com/123abc.png)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual([TextNode("This text only has an ![image](https://i.imgur.com/123abc.png)", TextType.PLAIN_TEXT)], new_nodes)

    def test_link_and_image(self):
        node = TextNode("This text has an ![image](https://i.imgur.com/123abc.png) and a [link](https://www.website.com)", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual(
                        [
                            TextNode("This text has an ![image](https://i.imgur.com/123abc.png) and a ", TextType.PLAIN_TEXT),
                            TextNode("link", TextType.LINK_TEXT, "https://www.website.com")
                        ],
                        new_nodes
                        )

    # TEXT TO TEXTNODES TESTS

    def test_text_to_textnodes(self):
        node = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        result_list = text_to_textnodes(node)
        self.assertListEqual(
                            [
                                TextNode("This is ", TextType.PLAIN_TEXT),
                                TextNode("text", TextType.BOLD_TEXT),
                                TextNode(" with an ", TextType.PLAIN_TEXT),
                                TextNode("italic", TextType.ITALIC_TEXT),
                                TextNode(" word and a ", TextType.PLAIN_TEXT),
                                TextNode("code block", TextType.CODE_TEXT),
                                TextNode(" and an ", TextType.PLAIN_TEXT),
                                TextNode("obi wan image", TextType.IMAGE_TEXT, "https://i.imgur.com/fJRm4Vk.jpeg"),
                                TextNode(" and a ", TextType.PLAIN_TEXT),
                                TextNode("link", TextType.LINK_TEXT, "https://boot.dev")
                            ],
                            result_list
                            )

    # BLOCK MARKDOWN TESTS

    def test_block_markdown(self):
        md = """
This is a **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks,
                         [
                             "This is a **bolded** paragraph",
                             "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                             "- This is a list\n- with items"
                         ],
                         )

    def test_block_markdown_extra_space(self):
        md = """


This is a **bolded** paragraph





This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line


- This is a list
- with items




"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks,
                         [
                             "This is a **bolded** paragraph",
                             "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                             "- This is a list\n- with items"
                         ]
                         )

    def test_block_markdown_empty(self):
        md = """
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])