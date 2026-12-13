import file_reader
import extractor
from report import show

file_path = input("Enter file name or path: ")
text = file_reader.open_file(file_path)
emails = extractor.ext_email(text)
phones = extractor.ext_phone(text)

show(emails, phones)

