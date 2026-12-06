import unittest
from generate_page import extract_title

class GeneratePage(unittest.TestCase):

    # EXTRACT TITLE TESTS

    def test_extract_title(self):
        md = "# This is a heading\nto a body of text\non a webpage"
        result = extract_title(md)
        self.assertEqual(result, "This is a heading")

    def test_extract_buried_title(self):
        md = "This is a body of text\non a webpage\n# with the heading buried"
        result = extract_title(md)
        self.assertEqual(result, "with the heading buried")

    def test_extract_title_no_heading(self):
        md = "This is a body of text\non a webpage\nwith no heading"
        self.assertRaises(Exception)