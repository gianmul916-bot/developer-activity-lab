import unittest
from app import add_task, complete_task

class TaskTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add_task([], " Lernen "), [{"title": "Lernen", "done": False}])

    def test_complete(self):
        original = add_task([], "Test")
        self.assertTrue(complete_task(original, 1)[0]["done"])
        self.assertFalse(original[0]["done"])

    def test_empty(self):
        with self.assertRaises(ValueError):
            add_task([], " ")

if __name__ == "__main__":
    unittest.main()
