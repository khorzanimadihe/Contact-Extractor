from src import file_reader, extractor
from src.report import show


def main(file_path):

   text = file_reader.open_file(file_path)
   if text is not None:
     emails = extractor.ext_email(text)
     phones = extractor.ext_phone(text)

     show(emails, phones)

if __name__ == "__main__":
   file_path = input("Enter file name or path: ")
   main(file_path)

