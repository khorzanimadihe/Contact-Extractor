from src import file_reader, extractor, excel_handler, file_cleaner
from src.report import show
import os


def main(file_path):

   while True:
      text = file_reader.open_file(file_path)
      if text is None:
           file_path = input("Please try again.Enter the file name or path: ")
           continue
      emails = extractor.ext_email(text)
      phones = extractor.ext_phone(text)
      show(emails, phones)
      saved = excel_handler.save(emails, phones)
      if saved:
                if os.path.exists(file_path):
                                  clean_path = file_path
                else:
                        clean_path = os.path.join("data", file_path)
                cleaned = file_cleaner.clean_file(clean_path, emails, phones)
                if not cleaned :
                        print("Excel was saved, but the original file could not be cleaned")
                
      break
      
if __name__ == "__main__":
         file_path = input("Enter file name or path: ")
         main(file_path)
      
