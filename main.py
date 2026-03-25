import os 
import json
from datetime import datetime

FILE_NAME = "expenses.json"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump([], f)


def load_expenses():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        # If file doesn't exist or is empty/corrupted, return empty list
        return []
    
def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense():
    item = input("Enter the item: ")

    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    
    expenses = load_expenses()
    expenses.append({
        "items": item,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })
    save_expenses(expenses)
    print("Expense added successfully!")

def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return
    
    print("\n--- Expenses List---")
    for i, exp in enumerate(expenses, start=1):
        date_str = exp.get('date', 'No date')
        print(f"{i}. {exp['items']} - ₦{exp['amount']} ({date_str})")

    total = sum(exp['amount'] for exp in expenses)
    print(f"\n Total Spending: ${total}")


def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses()
    try:
        index = int(input("Enter expense number to delete: ")) - 1
        removed = expenses.pop(index)
        save_expenses(expenses)
        print(f"🗑 Removed {removed['item']}")
    except:
        print("Invalid selection!")

def main():
    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Exit")
        
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
