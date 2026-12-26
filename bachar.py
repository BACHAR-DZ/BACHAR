import os
import string
import secrets
import time

R = "\033[1;31m"
G = "\033[1;32m"
C = "\033[1;36m"
W = "\033[1;37m"
X = "\033[0m"


def banner():
    os.system("clear")
    print(R + "╔════════════════════════════╗")
    print("          B A C H A R")
    print("╚════════════════════════════╝" + X)


def start():
    path = input(C + "\n[+] ID FILE PATH: " + X)

    try:
        with open(path, "r") as file:
            ids = [line.strip() for line in file if line.strip()]
    except OSError:
        print(R + "[!] Cannot open file!" + X)
        return

    print(G + f"\n[+] TOTAL IDS: {len(ids)}" + X)

    print(C + "\n[1] METHOD 1 - Local Demo")
    print("[2] METHOD 2 - Password Audit")
    print("[3] METHOD 3 - Strength Test" + X)

    method = input("\nChoose Method: ")

    if method not in ("1", "2", "3"):
        print(R + "Invalid method!" + X)
        return

    try:
        count = int(input("\n[+] HOW MANY PASSWORDS? "))
        if not 1 <= count <= 100:
            print(R + "Choose 1 to 100." + X)
            return
    except ValueError:
        print(R + "Invalid number!" + X)
        return

    passwords = []

    for i in range(count):
        password = input(f"[+] PASSWORD {i+1}: ")
        passwords.append(password)

    print(YELLOW if False else C)
    print("\n[+] STARTING LOCAL TEST...")

    results = []

    for user_id in ids:
        for password in passwords:
            score = 0
            score += len(password) >= 12
            score += any(c.isupper() for c in password)
            score += any(c.islower() for c in password)
            score += any(c.isdigit() for c in password)
            score += any(c in string.punctuation for c in password)

            results.append(
                f"ID: {user_id} | Strength: {score}/5"
            )

    with open("results.txt", "w") as file:
        file.write("\n".join(results))

    print(G + f"\n[+] COMPLETED: {len(results)}")
    print("[+] SAVED: results.txt" + X)


def main():
    while True:
        banner()
        print(G + "\n[1] START")
        print("[2] EXIT" + X)

        choice = input("\nChoose: ")

        if choice == "1":
            start()
            input("\nPress Enter...")
        elif choice == "2":
            print("\nGoodbye!")
            break
        else:
            print(R + "Invalid choice!" + X)
            time.sleep(1)


if __name__ == "__main__":
    main()
