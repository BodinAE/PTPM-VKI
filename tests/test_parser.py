import unittest
from src.parser import ForumParser


class TestParser(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()

    def test_parse(self):
        html = """
        <html>
            <body>
                <div class="answer_wrapper" id="answer_101">
                    <span class="user-summary__nickname">  Alice  </span>
                    <div class="answer__text">  First comment!  </div>
                </div>
                <div class="answer_wrapper" id="answer_202">
                    <span class="user-summary__nickname">Bob</span>
                    <div class="answer__text">Second comment.</div>
                </div>
            </body>
        </html>
        """
        result = self.parser.parse(html)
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