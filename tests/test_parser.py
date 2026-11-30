import unittest
from src.parser import ForumParser


class TestParser(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()
        with open("test_html.html", "r", encoding="utf-8") as file:
            self.html = file.read()

    def test_parse(self):

        result = self.parser.parse(self.html)
        expected = [
            {"id": 101, "name": "Alice", "message": "First comment!"},
            {"id": 202, "name": "Bob", "message": "Second comment."},
        ]
        self.assertEqual(result, expected)

    def test_parse_empty(self):
        result = self.parser.parse("<html><body></body></html>")
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()