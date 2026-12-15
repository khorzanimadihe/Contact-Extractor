import os
from openpyxl import Workbook

def save(emails, phones):
    try:
        os.makedirs("output", exist_ok=True)

        workbook = Workbook()
        sheet = workbook.active

        sheet.append(["Type", "Value"])

        for email in emails:
            sheet.append(["Email", email])

        for phone in phones:
            sheet.append(["Phone",phone])

        workbook.save("output/contacts.xlsx")

        print("File saved successfully!")
        return True

    except:
        print("Error saving file!")
        return False