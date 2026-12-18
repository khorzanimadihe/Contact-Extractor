import unittest
from src.extractor import ext_email, ext_phone

class TestExtractor(unittest.TestCase):
    def test_ext_email(self):
        text="My email is ali@gmail.com"
        result=ext_email(text)
        self.assertEqual(result, ["ali@gmail.com"])

    def test_multiple_emails(self):
        text="ali@gmail.com and sara@yahoo.com"
        result = ext_email(text)
        self.assertEqual(result, ["ali@gmail.com", "sara@yahoo.com"])

    def test_no_email(self):
        text="Hello World"
        result=ext_email(text)
        self.assertEqual(result, [])

    def test_ext_phone(self):
        text = "My phone is 09123456789"
        result = ext_phone(text)
        self.assertEqual(result, ["09123456789"])

    def test_no_phone(self):
        text = "Hello world" 
        result=ext_phone(text)
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()                       