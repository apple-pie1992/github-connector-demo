import unittest
from demo import greet

class TestGreet(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(greet("GitHub"), "Hello, GitHub, from GitHub Connector Demo")

    def test_empty(self):
        result = greet("")
        self.assertIn("Hello", result)

if __name__ == "__main__":
    unittest.main()
