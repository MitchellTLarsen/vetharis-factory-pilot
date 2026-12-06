import unittest
from src.greeting import greet

class GreetingTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greet("Vetharis"), "Hello, Vetharis!")

    def test_another_name(self):
        self.assertEqual(greet("Player"), "Hello, Player!")

if __name__ == "__main__":
    unittest.main()
