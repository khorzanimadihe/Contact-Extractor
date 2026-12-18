import unittest
from src.file_cleaner import clean_file


class TestFileCleaner(unittest.TestCase):

    def test_clean_file(self):
        file = open("test.txt", "w", encoding="utf-8")
        file.write("Email: ali@gmail.com Phone: 09123456789")
        file.close()

        result = clean_file(
            "test.txt",
            ["ali@gmail.com"],
            ["09123456789"]
        )

        self.assertTrue(result)

        file = open("test.txt", "r", encoding="utf-8")
        text = file.read()
        file.close()

        self.assertNotIn("ali@gmail.com", text)
        self.assertNotIn("09123456789", text)
        self.assertNotIn("Email: phone: ", text)

    def test_wrong_file_path(self):
        result = clean_file("wrong.txt", [], [])
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()