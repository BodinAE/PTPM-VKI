import unittest
from src.database import DatabaseRepository


class TestDatabaseRepository(unittest.TestCase):
    def setUp(self):
        self.db = DatabaseRepository(":memory:")

    def tearDown(self):
        self.db.db_conn.close()

    def test_add_and_get_by_id(self):
        added = self.db.add_comment(1, "Alice", "Hello world")
        self.assertTrue(added)
        result = self.db.get_by_id(1)
        self.assertEqual(result, (1, "Alice", "Hello world"))

    def test_get_by_id_not_found(self):
        result = self.db.get_by_id(999)
        self.assertIsNone(result)

    def test_add_duplicate_id(self):
        self.db.add_comment(1, "Alice", "First message")
        duplicate = self.db.add_comment(1, "Bob", "Duplicate ID message")
        self.assertFalse(duplicate)

    def test_add_comment_long_inputs(self):
        long_name = "A" * 300
        long_message = "B" * 9000
        added = self.db.add_comment(1, long_name, long_message)
        self.assertTrue(added)
        _, saved_name, saved_message = self.db.get_by_id(1)
        self.assertEqual(len(saved_name), 256)
        self.assertEqual(len(saved_message), 8096)


    def test_get_by_name_multiple_matches(self):
        self.db.add_comment(1, "Alice", "First post")
        self.db.add_comment(2, "Bob", "Bob's post")
        self.db.add_comment(3, "Alice", "Second post")

        results = self.db.get_by_name("Alice")
        expected = [
            (1, "Alice", "First post"),
            (3, "Alice", "Second post"),
        ]
        self.assertEqual(results, expected)

    def test_get_by_name_not_found(self):
        results = self.db.get_by_name("NonExistentUser")
        self.assertEqual(results, [])


    def test_update_existing(self):
        self.db.add_comment(1, "Alice", "Old message")
        updated = self.db.update(1, "New message")
        self.assertTrue(updated)
        self.assertEqual(self.db.get_by_id(1), (1, "Alice", "New message"))

    def test_update_non_existent(self):
        updated = self.db.update(999, "New message")
        self.assertFalse(updated)

    def test_update_long_message(self):
        self.db.add_comment(1, "Alice", "Short message")
        long_message = "X" * 9000
        updated = self.db.update(1, long_message)
        self.assertTrue(updated)
        _, _, saved_message = self.db.get_by_id(1)
        self.assertEqual(len(saved_message), 8096)

    def test_delete_existing(self):
        self.db.add_comment(1, "Alice", "To be deleted")
        deleted = self.db.delete(1)
        self.assertTrue(deleted)
        self.assertIsNone(self.db.get_by_id(1))

    def test_delete_non_existent(self):
        deleted = self.db.delete(999)
        self.assertFalse(deleted)


if __name__ == "__main__":
    unittest.main()