import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):

    # BASE NODE TESTS

    def test_prop(self):
        html_node = HTMLNode("tag", "value", None, {"prop_key": "prop_value"})
        html_node_actual = html_node.props_to_html()
        html_node_expected = ' prop_key="prop_value"'
        self.assertEqual(html_node_actual, html_node_expected)

    def test_none_prop(self):
        html_node = HTMLNode("tag", "value", None, None)
        html_node_actual = html_node.props_to_html()
        html_node_expected = ""
        self.assertEqual(html_node_actual, html_node_expected)

    def test_empty_prop(self):
        html_node = HTMLNode("tag", "value", None, {})
        html_node_actual = html_node.props_to_html()
        html_node_expected = ""
        self.assertEqual(html_node_actual, html_node_expected)

    def test_multi_props(self):
        html_node = HTMLNode("tag", "value", None, {"key1": "value1", "key2": "value2"})
        html_node_actual = html_node.props_to_html()
        html_node_expected = ' key1="value1" key2="value2"'
        self.assertEqual(html_node_actual, html_node_expected)

    # LEAF NODE TESTS

    def test_leaf_to_html_p(self):
        leaf_node = LeafNode("p", "Hello, world!")
        self.assertEqual(leaf_node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_value(self):
        leaf_node = LeafNode("dd", "Hello, world!", {"leaf_key": "leaf_value"})
        self.assertEqual(leaf_node.to_html(), '<dd leaf_key="leaf_value">Hello, world!</dd>')

    def test_leaf_to_html_no_tag(self):
        leaf_node = LeafNode(None, "Hello, world!")
        self.assertEqual(leaf_node.to_html(), "Hello, world!")

    def test_leaf_to_html_no_value(self):
        leaf_node = LeafNode("h1", None)
        with self.assertRaises(ValueError):
            leaf_node.to_html()

    # PARENT NODE TESTS

    def test_parent_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_parent_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

    def test_parent_to_html_no_tag(self):
        children = LeafNode("a", "child")
        parent_node = ParentNode(None, [children])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parent_to_html_no_child(self):
        parent_node = ParentNode("span", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parent_to_html_many_children(self):
        child_node_1 = LeafNode("a", "first child")
        child_node_2 = LeafNode(None, "second child")
        child_node_3 = LeafNode("b", "third child")
        child_node_4 = LeafNode(None, "fourth child")
        parent_node = ParentNode("div", [child_node_1, child_node_2,
                                         child_node_3, child_node_4])
        self.assertEqual(parent_node.to_html(), "<div><a>first child</a>second child<b>third child</b>fourth child</div>")

    def test_parent_to_html_with_prop(self):
        child_node = LeafNode("a", "child")
        parent_node = ParentNode("div", [child_node], {"key": "value"})
        self.assertEqual(parent_node.to_html(), '<div key="value"><a>child</a></div>')

    # MAIN
    
    if __name__ == "__main__":
        unittest.main()