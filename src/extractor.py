import re


def ext_email(text):
    emails = []
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    while re.search(pattern, text):
        match = re.search(pattern, text)
        email = match.group()
        emails.append(email)
        text = text.replace(email, '', 1)

    return emails


def ext_phone(text):
    phones = []
    pattern = r'\+98\d{10}|09\d{9}|0\d{2}-\d{8}|\(0\d{2}\) \d{8}'

    while re.search(pattern, text):
        match = re.search(pattern, text)
        phone = match.group()
        phones.append(phone)
        text = text.replace(phone, '', 1)

    return phones