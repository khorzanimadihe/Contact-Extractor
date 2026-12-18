# Contact-Extractor

![Contact Extractor Project Cover](./assets/project_cover.png)s
This project was developed as the final project of the AIM Academy Summer Bootcamp, instructed by [Daniyal Iranmehr](https://github.com/Daniyaliranmehr). It was completed in collaboration with [Madihe Khorzani](https://github.com/khorzanimadihe) and [Fateme Khodabakhshi](https://github.com/fateme-khodabakhshi).

## Project Introduction
Contact-Extractor is a Python-based project designed to extract email addresses and phone numbers from text files. It identifies contact information using regular expressions, displays the extracted data in a report, saves the results in an Excel file, and removes the extracted contact information from the original text while preserving the remaining content.

## Features
- Reads text files (`.txt`) and extracts their content.
- Extracts email addresses from text files.
- Extracts phone numbers in different formats from text files.
- Rejects invalid email addresses and phone numbers.
- Displays a contact report containing the total number and complete list of extracted emails and phone numbers.
- Saves all extracted contact information into an Excel file (`.xlsx`).
- Organizes the Excel data into two columns: `Type` and `Value`.
- Stores the generated Excel file in the `output/` directory.
- Removes extracted email addresses and phone numbers from the original text file only after successfully saving the Excel file.
- Preserves the remaining text content without damaging it.
- Handles missing files and other potential errors with appropriate messages.

## Project structure
```text
Contact-Extractor/
│
├── data/
│   ├── contacts.txt
│   ├── empty.txt
│   └── no_contacts.txt
│
├── output/
│   └── contacts.xlsx
│
├── src/
│   ├── init.py
│   ├── excel_handler.py
│   ├── extractor.py
│   ├── file_cleaner.py
│   ├── file_reader.py
│   ├── main.py
│   └── report.py
│
├── test/
│   ├── test_excel_handler.py
│   ├── test_extractor.py
│   ├── test_file_cleaner.py
│   ├── test_file_reader.py
│   ├── test_main.py
│   └── test_report.py
│
├── .gitignore
├── README.md
├── requirements.txt
└── test.txt
```


## Installation
1. Clone the repository:
```bash 
git clone https://github.com/khorzanimadihe/Contact-Extractor.git
``` 
2. Navigate to the project directory:
```bash 
cd Contact-Extractor 
```
3. Install the required dependencies:
``` bash 
python -m pip install -r requirements.txt
```

## How to Run
Run the following command from the project root directory:
``` bash 
python -m src.main
``` 
Then enter the name or path of the text file when prompted.
Example:
``` text
Enter file name or path: contacts.txt
 ```

## Testing
The project uses Python's built-in unittest framework for unit testing.
To run all tests, execute the following command from the project root directory:
``` bash
python -m unittest discover -s test -v
```

## Sample Input and Output:

### Sample input:
```text
Welcome to Sepehr Tech Company
Founded in 2015, Tehran, Iran
General inquiries: info@sepehrtech.com
Phone: 021-88123456
Sales Department
Manager: Ali Rezaei
Email: ali.rezaei@sepehrtech.co.ir
Mobile: 09123456789
Support Team
Email: support@sepehrtech.com
Hotline: (021) 77654321
Mobile: +989351234567
Our office is open from Saturday to Wednesday, 8:00 to 16:00.
Invalid examples that must NOT be extracted: ali@@test, user@.com, 0912345
```
### Sample output:

```text
===== Contact Report =====

Emails found: 3
  1. info@sepehrtech.com
  2. ali.rezaei@sepehrtech.co.ir
  3. support@sepehrtech.com

Phone numbers found: 4
  1. 021-88123456
  2. 09123456789
  3. (021) 77654321
  4. +989351234567
  
```



