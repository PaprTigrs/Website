import unittest

from block_markdown import markdown_to_blocks, block_to_block_type, markdown_to_html_node, extract_title
from block_markdown import BlockType

class TestInlineMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_2(self):
        md = """
# This is a headline.



This is **bolded** paragraph after an empty set of lines

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
- and items
"""
        blocks = markdown_to_blocks(md)
        assert len(blocks) == 4

    def test_heading_level_1(self):
        block = "# Heading text"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_heading_level_6(self):
        block = "###### Deep heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_heading_missing_space(self):
        block = "###NoSpace"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_heading_too_many_hashes(self):
        block = "####### Too many"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)



    def test_code_block(self):
        block = "```\nprint('hi')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_block_missing_end(self):
        block = "```\nprint('hi')"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)



    def test_quote_single_line(self):
        block = "> quoted text"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_multi_line(self):
        block = "> a\n> b\n> c"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_invalid_line(self):
        block = "> a\nb\n> c"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)



    def test_unordered_list_single(self):
        block = "- item"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED)

    def test_unordered_list_multi(self):
        block = "- a\n- b\n- c"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED)

    def test_unordered_list_invalid(self):
        block = "- a\nb\n- c"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)



    def test_ordered_list_valid(self):
        block = "1. a\n2. b\n3. c"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED)

    def test_ordered_list_wrong_start(self):
        block = "2. a\n3. b"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_wrong_increment(self):
        block = "1. a\n3. b\n4. c"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


    def test_paragraph(self):
        md = "Hello world"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, "<div><p>Hello world</p></div>")

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_simple_h1(self):
        markdown = "# Hello"
        self.assertEqual(extract_title(markdown), "Hello")

    def test_h1_with_spaces(self):
        markdown = "   #   Hello World   "
        self.assertEqual(extract_title(markdown), "Hello World")

    def test_uses_first_h1_only(self):
        markdown = "# First\n\n# Second"
        self.assertEqual(extract_title(markdown), "First")

    def test_raises_if_no_h1(self):
        markdown = "## Not main\nSome text"
        with self.assertRaises(Exception):
            extract_title(markdown)

