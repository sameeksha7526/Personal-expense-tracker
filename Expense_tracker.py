import csv
import os

FILENAME = "expenses.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Category", "Amount", "Description"])


# Add expense
def add_expense():
    try:
        expense_id = input("Enter Expense ID: ")
        category = input("Enter Category: ")
        amount = float(input("Enter Amount: "))
        description = input("Enter Description: ")

        with open(FILENAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([expense_id, category, amount, description])

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


# View expenses
def view_expenses():
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


# Calculate total expenses
def total_expenses():
    total = 0

    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print("Total Expenses:", total)


# Main menu
while True:
    print("\nPERSONAL EXPENSE TRACKER")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
