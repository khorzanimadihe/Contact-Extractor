import unittest
from src import main , file_reader , extractor
from unittest.mock import patch
from src.report import show
class TestMain(unittest.TestCase):
    def test_path(self):
        with patch("src.main.file_reader.open_file", return_value = "sample text"):
         with patch("src.main.extractor.ext_phone" , return_value = []):
           with patch("src.main.extractor.ext_email", return_value =[] ):
               with patch("src.main.show"):
                   result = main.main("contacts.txt")
        self.assertIsNone(result)

    def test_file_not_found(self):
       with patch("src.main.file_reader.open_file", return_value = None):
          with patch("src.main.extractor.ext_phone") as mock_phone:
             with patch("src.main.extractor.ext_email") as mock_email:
                with patch("src.main.show") as mock_show:
                   result = main.main("unknown.txt")
       self.assertIsNone(result)
       mock_phone.assert_not_called()
       mock_email.assert_not_called()
       mock_show.assert_not_called() 

    def test_empty_file(self):
       with patch("src.main.file_reader.open_file",return_value = "" ):
          with patch("src.main.extractor.ext_phone", return_value =[]) as mock_phone:
            with patch("src.main.extractor.ext_email", return_value = []) as mock_email:
              with patch("src.main.show") as mock_show:
               result = main.main("empty.txt")
       self.assertIsNone(result)
       mock_phone.assert_called_once_with("")
       mock_email.assert_called_once_with("")
       mock_show.assert_called_once_with([],[])

    def test_no_contacts_file(self):
        with patch("src.main.file_reader.open_file",return_value = "hello" ):
          with patch("src.main.extractor.ext_phone", return_value =[]) as mock_phone:
            with patch("src.main.extractor.ext_email", return_value =[]) as mock_email:
              with patch("src.main.show") as mock_show:
               result = main.main("no_contacts.txt")
        self.assertIsNone(result)
        mock_phone.assert_called_once_with("hello")
        mock_email.assert_called_once_with("hello")
        mock_show.assert_called_once_with([], [])