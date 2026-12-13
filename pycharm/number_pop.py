import string
import secrets

target = "Unkn@123"
attempts = 0

while True:
    uppercase = secrets.choice(string.ascii_uppercase)

    lowercase = "".join(
        secrets.choice(string.ascii_lowercase)
        for _ in range(3)
    )

    numbers = "".join(
        secrets.choice(string.digits)
        for _ in range(3)
    )

    password = uppercase + lowercase + "@" + numbers

    attempts += 1

    print("Attempt:", attempts, "Password:", password)

    if password == target:
        print("\nPASSWORD FOUND!")
        print("Password:", password)
        print("Total attempts:", attempts)
        break