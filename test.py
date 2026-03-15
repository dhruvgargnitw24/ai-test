import os
import sqlite3

# insecure database connection
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    # SQL Injection vulnerability
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    cursor.execute(query)

    result = cursor.fetchone()

    if result:
        print("Login successful")
    else:
        print("Invalid credentials")

def read_file():
    filename = input("Enter file name to read: ")

    # Path traversal vulnerability
    with open(filename, "r") as f:
        print(f.read())

def run_command():
    cmd = input("Enter command to run: ")

    # Command injection vulnerability
    os.system(cmd)

def calculate_discount(price, discount):
    # Logic bug: division by zero possible
    return price - (price / discount)

def main():
    while True:
        print("\n1. Login")
        print("2. Read File")
        print("3. Run Command")
        print("4. Discount Calculator")
        print("5. Exit")

        choice = input("Choice: ")

        if choice == "1":
            login()
        elif choice == "2":
            read_file()
        elif choice == "3":
            run_command()
        elif choice == "4":
            p = float(input("Price: "))
            d = float(input("Discount: "))
            print("Final Price:", calculate_discount(p, d))
        elif choice == "5":
            break

main()
