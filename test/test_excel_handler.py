import unittest
import os
from openpyxl import load_workbook
from src.excel_handler import save


class TestExcelHandler(unittest.TestCase):

    def test_save_error(self):
        result = save(None, None)
        self.assertFalse(result)

    def test_save_excel(self):
        emails = ["ali@gmail.com"]
        phones = ["09123456789"]

        result = save(emails, phones)

        self.assertTrue(result)

        self.assertTrue(os.path.exists("output/contacts.xlsx"))

        workbook = load_workbook("output/contacts.xlsx")
        sheet = workbook.active

        self.assertEqual(sheet["A1"].value, "Type")
        self.assertEqual(sheet["B1"].value, "Value")

        self.assertEqual(sheet["A2"].value, "Email")
        self.assertEqual(sheet["B2"].value, "ali@gmail.com")

        self.assertEqual(sheet["A3"].value, "Phone")
        self.assertEqual(sheet["B3"].value, "09123456789")

        workbook.close()


if __name__ == "__main__":
    unittest.main()