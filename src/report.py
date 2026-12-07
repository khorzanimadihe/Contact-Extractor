def count_email(emails):
    return len(emails)

def count_phone(phones):
   return len(phones)

def list_email(emails):
    for i,email in enumerate(emails, 1):
        print(i," . ",email)

def list_phone(phones):
    for i,phone in enumerate(phones, 1):
        print(i," . ",phone)

def show(emails, phones):
    print("*" * 10+ " Contact Report "+ "*" * 10)
    print("Emails found: ", count_email(emails))
    list_email(emails)
    print("\n", 
          "Phone numbers found: ", count_phone(phones))
    list_phone(phones)

    



