import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import LeafNode
from read import split_nodes_delimiter, extract_markdown_images, extract_markdown_link
from read import split_nodes_image, split_nodes_link

class TestTextNode(unittest.TestCase):
    def test_split_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        #print(new_nodes)
        self.assertEqual(len(new_nodes), 3)

    def test_split_bold(self):
        node = TextNode("This is **text** with two **bold** words", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        #print(new_nodes)
        self.assertEqual(len(new_nodes), 5)

    def test_split_direct(self):
        node = TextNode("bold _text_ shouldn't be split", TextType.BOLD)
        new_node = split_nodes_delimiter([node], "_", TextType.ITALIC)
        test_node = [TextNode("bold _text_ shouldn't be split", TextType.BOLD)]
        self.assertEqual(new_node, test_node)

    def test_split_2nodes(self):
        nodes = [TextNode("This is text with a `code block` word", TextType.TEXT), TextNode("This is a text without splits", TextType.TEXT)
                , TextNode("This is a 2nd text with a `code block` word", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        #print(new_nodes)
        self.assertEqual(len(new_nodes), 7)

    def test_split_empty(self):
        node = TextNode("`code` at the start", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(len(new_nodes), 2)
        test_node = TextNode("code", TextType.CODE)
        self.assertEqual(new_nodes[0], test_node)

    def test_split_exception(self):
        node = TextNode("This is faulty text with a `code block word", TextType.TEXT)
        with self.assertRaises(Exception):
            new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)

    def test_split_exception_2(self):
        node = TextNode("This is 'faulty' text with a `code block word", TextType.TEXT)
        with self.assertRaises(Exception):
            new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)

    def test_split_mixed_nodes(self):
        nodes = [TextNode("This is text with a _italic_ word", TextType.TEXT), TextNode("This is bold text", TextType.BOLD)
                , TextNode("This is text with no blocks", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        #print(new_nodes)
        self.assertEqual(len(new_nodes), 5)
        expected = [TextNode("This is text with a " , TextType.TEXT, None), TextNode("italic", TextType.ITALIC, None), TextNode( " word", TextType.TEXT, None) 
                    , TextNode("This is bold text", TextType.BOLD, None), TextNode("This is text with no blocks", TextType.TEXT, None)]
        self.assertEqual(new_nodes, expected)

    def test_regex_1(self):
        test_image = "this is a test to extract ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        #print(extract_markdown_images(test_image))
        matched = extract_markdown_images(test_image)
        self.assertListEqual(matched, [("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")])

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_2_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
            "this is a test to extract ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")], matches)

    def test_extract_markdown_link(self):
        matches = extract_markdown_link(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")],matches)

    def test_image_split_nolink(self):
        node = TextNode("This is a text without a link", TextType.TEXT)
        new_node = split_nodes_image([node])
        self.assertEqual(new_node[0].text, "This is a text without a link")

    
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )
    def test_split_images2(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_images3(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_images_withbold(self):
        nodes = [
            TextNode("a![x](u1)", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode("b![y](u2)", TextType.TEXT)
        ]
        new_nodes = split_nodes_image(nodes)
        self.assertListEqual(
            [
                TextNode("a", TextType.TEXT),
                TextNode("x", TextType.IMAGE, "u1"),
                TextNode("bold", TextType.BOLD),
                TextNode("b", TextType.TEXT),
                TextNode("y", TextType.IMAGE, "u2")
            ],
            new_nodes,
        )

    def test_image_split_wronglink(self):
        node = TextNode("wow ![not closed", TextType.TEXT)
        new_node = split_nodes_image([node])
        self.assertEqual(new_node[0].text, "wow ![not closed")


if __name__ == "__main__":
    unittest.main()