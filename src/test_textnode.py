import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    
    def test_same_text_not_type(self):
        a = TextNode("Test1", TextType.BOLD)
        b = TextNode("Test1", TextType.ITALIC)
        self.assertNotEqual(a, b)
    
    def test_same_text_type_not_url(self):
        a = TextNode("Test1", TextType.BOLD)
        b = TextNode("Test1", TextType.BOLD, "www.boot.dev")
        self.assertNotEqual(a, b)

    def text_not_same_text_same_everything_else(self):
        a = TextNode("Test1", TextType.BOLD, "www.boot.dev")
        b = TextNode("Test2", TextType.BOLD, "www.boot.dev")
        self.assertNotEqual(a, b)


if __name__ == "__main__":
    unittest.main()
