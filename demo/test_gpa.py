import unittest

from gpa import gpa, load
from grading import credits_from_code


class TestGPA(unittest.TestCase):
    def test_credits(self):
        self.assertEqual(credits_from_code("CSCI 31043"), 3)
        self.assertEqual(credits_from_code("CSCI 32014"), 4)

    def test_gpa(self):
        self.assertEqual(gpa(load()), 3.55)


if __name__ == "__main__":
    unittest.main()
