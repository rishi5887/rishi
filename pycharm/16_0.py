import string
import secrets

uppercase = secrets.choice(string.ascii_uppercase)
lowercase = ''.join(secrets.choice(string.ascii_lowercase)for _ in range(3))
numbers = ''.join(secrets.choice(string.digits)for _ in range(3))
password = uppercase +lowercase + "@"+ numbers
print(f"Your randomised password is---> {password}")
while True:
    password == "Unkn@123"
    print("PAssoword found!")
    break