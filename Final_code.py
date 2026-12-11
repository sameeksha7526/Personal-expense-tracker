import csv
import json
import os

FILENAME = "expenses.csv"
JSON_FILE = "expenses.json"

# Create CSV file if it doesn't exist
def create_file():
    if not os.path.exists(FILENAME):
        with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Category", "Amount", "Description"])

# Read all expenses
def read_expenses():
    create_file()

    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)
        return list(reader)

# Add expense
def add_expense():
    try:
        expense_id = input("Enter Expense ID: ")

        expenses = read_expenses()

        if any(e["ID"] == expense_id for e in expenses):
            print("Expense ID already exists!")
            return

        category = input("Enter Category: ")
        amount = float(input("Enter Amount: "))

        if amount < 0:
            print("Amount cannot be negative!")
            return

        description = input("Enter Description: ")

        with open(FILENAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                expense_id, category, amount, description
            ])

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")

# View expenses
def view_expenses():
    expenses = read_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("\n--- ALL EXPENSES ---")

    for expense in expenses:
        print(expense)

# Search expense
def search_expense():
    expense_id = input("Enter Expense ID: ")
    expenses = read_expenses()

    for expense in expenses:
        if expense["ID"] == expense_id:
            print("\nExpense Found!")
            print(expense)
            return

    print("Expense not found!")

# Update expense
def update_expense():
    expense_id = input("Enter Expense ID to update: ")
    expenses = read_expenses()

    for expense in expenses:
        if expense["ID"] == expense_id:
            try:
                expense["Category"] = input("Enter New Category: ")
                amount = float(input("Enter New Amount: "))

                if amount < 0:
                    print("Amount cannot be negative!")
                    return

                expense["Amount"] = str(amount)
                expense["Description"] = input(
                    "Enter New Description: "
                )

                save_expenses(expenses)
                print("Expense updated successfully!")
                return

            except ValueError:
                print("Please enter a valid amount!")
                return

    print("Expense not found!")

# Delete expense
def delete_expense():
    expense_id = input("Enter Expense ID to delete: ")
    expenses = read_expenses()

    updated_expenses = [
        expense for expense in expenses
        if expense["ID"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense not found!")
        return

    save_expenses(updated_expenses)
    print("Expense deleted successfully!")

# Save expenses to CSV
def save_expenses(expenses):
    with open(FILENAME, "w", newline="") as file:
        fieldnames = ["ID", "Category", "Amount", "Description"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)

# Calculate total expenses
def total_expenses():
    expenses = read_expenses()
    total = 0

    for expense in expenses:
        total += float(expense["Amount"])

    print("Total Expenses: ₹", total)

# Export expenses to JSON
def export_json():
    expenses = read_expenses()

    with open(JSON_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

    print("Expenses exported to JSON successfully!")

# Main menu
def main():

    create_file()

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Calculate Total Expenses")
        print("7. Export to JSON")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_expense()

        elif choice == "4":
            update_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            total_expenses()

        elif choice == "7":
            export_json()

        elif choice == "8":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")

# Run program
if __name__ == "__main__":
    main()
