import os
import secrets
import string

os.system("clear")

print("\033[1;31m")
print("╔════════════════════════════╗")
print("       B A C H A R")
print("╚════════════════════════════╝")

print("\033[1;32m")
print("\n[1] Generate Password")
print("[2] Check Password Strength")
print("[3] About BACHAR")
print("[0] Exit")

choice = input("\nChoose : ")

if choice == "1":
    chars = string.ascii_letters + string.digits
    password = ''.join(secrets.choice(chars) for _ in range(16))
    print("\nYour Password:", password)

elif choice == "2":
    password = input("Enter password: ")
    if len(password) >= 12:
        print("Password: Strong length")
    else:
        print("Password: Short length")

elif choice == "3":
    print("BACHAR TOOL - Python Project")

elif choice == "0":
    print("Goodbye!")

else:
    print("Invalid choice")
