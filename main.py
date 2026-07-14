import csv
import os

FILE_NAME = "expenses.csv"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Description", "Amount"])


def add_expense():
    category = input("Enter Category: ")
    description = input("Enter Description: ")
    amount = float(input("Enter Amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([category, description, amount])

    print("Expense Added Successfully!\n")


def view_expenses():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\n----- Expense List -----")
        for row in reader:
            print(f"Category: {row[0]}")
            print(f"Description: {row[1]}")
            print(f"Amount: ₹{row[2]}")
            print("-" * 25)
            total += float(row[2])

    print(f"Total Expense: ₹{total:.2f}\n")


def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += float(row[2])

    print(f"\nTotal Expense = ₹{total:.2f}\n")


while True:
    print("====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!\n")