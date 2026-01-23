import unittest

from textnode import TextNode, TextType, text_node_to_html_node, split_nodes_delimiter



class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_dif_text(self):
        node = TextNode("example node", TextType.BOLD, "https://boot.dev")
        node2 = TextNode("This is a text node", TextType.BOLD, "https://boot.dev")
        self.assertNotEqual(node, node2)

    def test_eq_text_type(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("This is a text node", TextType.BOLD, None)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_italic(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_exception(self):
        node = TextNode("This is a text node", "soft")
        with self.assertRaises(Exception):
           node.text_node_to_html_Node()

    def test_split_mixed_text_and_non(self):
        text_node = TextNode("plain and `code`", TextType.TEXT)
        non_text_node = TextNode("already bold", TextType.BOLD)
        nodes = [text_node, non_text_node]
        new_nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        assert len(new_nodes) == 3

        assert new_nodes[0].text == "plain and "
        assert new_nodes[0].text_type == TextType.TEXT

        assert new_nodes[1].text == "code"
        assert new_nodes[1].text_type == TextType.CODE

        assert new_nodes[2].text == "already bold"
        assert new_nodes[2].text_type == TextType.BOLD

    def test_split_unmatched(self):
        node = TextNode("this has **no closing", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)


if __name__ == "__main__":


    unittest.main()