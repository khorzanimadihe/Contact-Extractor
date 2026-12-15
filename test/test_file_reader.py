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

    def test_read_empty_name_file(self):
        result = open_file(" ")
        self.assertIsNone(result)

    def test_read_empty_file(self):
        result = open_file("empty.txt")
        self.assertEqual(result, "")

    def test_read_unavailable_file(self):
        result = open_file("src/unavailable.txt")
        self.assertEqual(result, None)

    def test_read_no_contacts_file(self):
        result = open_file("no_contacts.txt")
        self.assertEqual(result, "hello")
        
        

