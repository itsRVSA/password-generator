import secrets
import string

letters = string.ascii_letters
digits = string.digits
special_chars = string.punctuation

selection_list = letters + digits + special_chars
password_len = 10

while True:
    password = ''
    for i in range(password_len):
        password += secrets.choice(selection_list)
    
    if (any(char in special_chars for char in password) and 
        sum(char in digits for char in password) >= 2):
        break

print(password)
