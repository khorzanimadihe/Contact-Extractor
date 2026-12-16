import unittest
from src.report import count_phone, count_email, list_phone, list_email, show
from unittest.mock import patch

class TestReport(unittest.TestCase):
    def test_count_email(self):
        emails = ["email1@gmail.com","email2@gmail.com", "email3@gmail.com" ]
        self.assertEqual(count_email(emails), 3)

    def test_count_phone(self):
        phones = ["09123456789","021-12345678","+989123456789"]
        self.assertEqual(count_phone(phones), 3)

    def test_list_email(self):
        emails = ["email1@gmail.com","email2@gmail.com", "email3@gmail.com" ]
        with patch("builtins.print") as mock_print:
            list_email(emails)
        self.assertEqual(mock_print.call_count, 3)

    def test_list_phone(self):
        phones = ["09123456789","021-12345678","+989123456789"]
        with patch("builtins.print") as mock_print:
            list_phone(phones)
        self.assertEqual(mock_print.call_count, 3)

    def test_show(self):
        emails = ["email1@gmail.com","email2@gmail.com", "email3@gmail.com" ]
        phones =  ["09123456789","021-12345678","+989123456789"]
        with patch("builtins.print") as mock_print:
            show(emails, phones)
        self.assertEqual(mock_print.call_count, 9) 