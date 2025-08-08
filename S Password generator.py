import random
import string

def generate_password():
    length = int(input("Enter password length: "))
    use_special = input("Include special characters? (y/n): ").lower() == 'y'
    chars = string.ascii_letters + string.digits
    if use_special:
        chars += string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    print(f"Generated password: {password}")

generate_password()