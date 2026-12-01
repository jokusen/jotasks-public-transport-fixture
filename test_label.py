import unittest

from label import label


class Labels(unittest.TestCase):
    def test_existing_label(self):
        self.assertEqual(label("hello"), "hello")


if __name__ == "__main__":
    unittest.main()
