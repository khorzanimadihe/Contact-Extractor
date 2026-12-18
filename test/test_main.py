import unittest
from src import main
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
      with patch("src.main.file_reader.open_file",side_effect=[None, "sample text"])as mock_reader:
        with patch("builtins.input", return_value="contacts.txt"):
            with patch("src.main.extractor.ext_phone", return_value=[]):
                with patch("src.main.extractor.ext_email", return_value=[]):
                    with patch("src.main.show"):
                        with patch("src.main.excel_handler.save", return_value=True):
                            with patch("src.main.file_cleaner.clean_file", return_value=True):
                                result = main.main("unknown.txt")

      self.assertIsNone(result)
      self.assertEqual(mock_reader.call_count, 2)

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

    import unittest
from src import main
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
      with patch("src.main.file_reader.open_file",side_effect=[None, "sample text"])as mock_reader:
        with patch("builtins.input", return_value="contacts.txt"):
            with patch("src.main.extractor.ext_phone", return_value=[]):
                with patch("src.main.extractor.ext_email", return_value=[]):
                    with patch("src.main.show"):
                        with patch("src.main.excel_handler.save", return_value=True):
                            with patch("src.main.file_cleaner.clean_file", return_value=True):
                                result = main.main("unknown.txt")

      self.assertIsNone(result)
      self.assertEqual(mock_reader.call_count, 2)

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