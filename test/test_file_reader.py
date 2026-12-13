import unittest
from src.file_reader import open_file

class TestFileReader(unittest.TestCase):

    def test_read_file_by_path(self):
        result = open_file("data/contacts.txt")
        self.assertIsNotNone(result)

    def test_read_file_by_name(self):
        result = open_file("contacts.txt")
        self.assertIsNotNone(result)

    def test_read_file_with_capitals(self):
        result = open_file("CONTACTS.TXT")
        self.assertIsNotNone(result)
