import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            "a",
            "click me",
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            },
        )
        result = node.props_to_html()
        self.assertEqual(
            result,
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_to_html_none(self):
        node = HTMLNode("a", "words")
        result = node.props_to_html()
        self.assertEqual(result, "")

    def test_htmlnode_constructor(self):
        children = [HTMLNode("span", "child")]
        node = HTMLNode(
            tag="div",
            value="hi",
            children=children,
            props={"class": "welcome"},
        )

        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "hi")
        self.assertEqual(node.children, children)
        self.assertEqual(node.props, {"class": "welcome"})

    def test_htmlnode_not_implemented(self):
        node = HTMLNode("a", "b")
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link(self):
        node = LeafNode("a", "Click", {"href": "https://example.com"})
        self.assertEqual(node.to_html(), '<a href="https://example.com">Click</a>')

    def test_leafnode_no_value(self):
        node = LeafNode("a", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_to_html_raw_text(self):
        node = LeafNode(None, "Just text")
        self.assertEqual(node.to_html(), "Just text")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_parentnode_no_tag(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode(None, children=[child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parentnode_no_children(self):
        parent_node = ParentNode("a", None, props=None)
        with self.assertRaises(ValueError):
            parent_node.to_html()



if __name__ == "__main__":
    unittest.main()