import random, string

length = int(input("Enter password length: "))
chars = string.ascii_letters + string.digits + "@#$%"
password = "".join(random.choice(chars) for i in range(length))
print("Generated Password:", password)

if length >= 12:
    print("Strength: Strong")
elif length >= 8:
    print("Strength: Medium")
else:
    print("Strength: Weak")
