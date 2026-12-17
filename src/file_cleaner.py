def clean_file(file_path, emails, phones):
    try:
        file = open(file_path, "r", encoding="utf_8")
        text=file.read()
        file.close()

        for email in emails:
            text = text.replace(email, "", 1)

        for phone in phones:
            text = text.replace(phone, "", 1)

        file = open(file_path, "w", encoding = "utf_8")
        file.write(text)
        file.close()

        print("File cleaned successfully!")
        return True

    except Exception as error:
        print("Error cleaning file:", error)
        return False        
                