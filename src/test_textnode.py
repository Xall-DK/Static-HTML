import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import LeafNode

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)


    def test_eq2(self):
            node = TextNode("This is a text node", TextType.ITALIC, "www.google.dk")
            node2 = TextNode("This is a text node", TextType.ITALIC, "www.google.dk")
            self.assertEqual(node, node2)
    
    def test_noteq(self):
            node = TextNode("This is a text node", TextType.BOLD)
            node2 = TextNode("This is a text node", TextType.ITALIC)
            self.assertNotEqual(node, node2)

    def test_noteq2(self):
            node = TextNode("This is a text node", TextType.IMAGE, "www.google.dk")
            node2 = TextNode("This is a text node", TextType.LINK, "www.google.dk")
            self.assertNotEqual(node, node2)

    def test_eq3(self):
            node = TextNode("This is a text node", TextType.IMAGE, "www.google.dk")
            node2 = TextNode("This is a text node", TextType.IMAGE, "www.google.dk")
            self.assertEqual(node, node2)
    
    def test_bold(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold node")


    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_link(self):
        node = TextNode("Click me!", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.props, {"href": "https://www.google.com"})

    def test_img(self):
        node = TextNode("See me!", TextType.IMAGE, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.props, {"src": "https://www.google.com", "alt": "See me!"})
  

if __name__ == "__main__":
    unittest.main()