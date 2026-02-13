import json
import os
from datetime import datetime


class ExpenseTracker:
    FILE_NAME = "expenses.json"

    def __init__(self):
        self.expenses = self.load_expenses()

    # ----------------------------
    # File Handling
    # ----------------------------
    def load_expenses(self):
        if not os.path.exists(self.FILE_NAME):
            return []
        with open(self.FILE_NAME, "r") as file:
            return json.load(file)

    def save_expenses(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump(self.expenses, file, indent=4)

    # ----------------------------
    # Core Features
    # ----------------------------
    def add_expense(self):
        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Invalid amount.")
            return

        category = input("Enter category (Food, Travel, Bills, etc): ").strip().capitalize()
        description = input("Enter description: ").strip()

        date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
        if date_input == "":
            date = datetime.today().strftime("%Y-%m-%d")
        else:
            try:
                datetime.strptime(date_input, "%Y-%m-%d")
                date = date_input
            except ValueError:
                print("Invalid date format.")
                return

        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": date
        }

        self.expenses.append(expense)
        self.save_expenses()
        print("Expense added successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded.")
            return

        for i, expense in enumerate(self.expenses, start=1):
            print(f"{i}. ₹{expense['amount']} | {expense['category']} | {expense['description']} | {expense['date']}")

    def delete_expense(self):
        self.view_expenses()
        if not self.expenses:
            return

        try:
            choice = int(input("Enter expense number to delete: "))
            if 1 <= choice <= len(self.expenses):
                removed = self.expenses.pop(choice - 1)
                self.save_expenses()
                print(f"Deleted expense: {removed['description']}")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input.")

    def total_spending(self):
        total = sum(expense["amount"] for expense in self.expenses)
        print(f"Total Spending: ₹{total}")

    def filter_by_category(self):
        category = input("Enter category to filter: ").strip().capitalize()
        filtered = [e for e in self.expenses if e["category"] == category]

        if not filtered:
            print("No expenses found for this category.")
            return

        for expense in filtered:
            print(f"₹{expense['amount']} | {expense['description']} | {expense['date']}")

    def monthly_summary(self):
        summary = {}

        for expense in self.expenses:
            month = expense["date"][:7]  # YYYY-MM
            summary[month] = summary.get(month, 0) + expense["amount"]

        if not summary:
            print("No expenses recorded.")
            return

        print("Monthly Summary:")
        for month, total in summary.items():
            print(f"{month} : ₹{total}")


# ----------------------------
# Main Program
# ----------------------------
def main():
    tracker = ExpenseTracker()

    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Total Spending")
        print("5. Filter by Category")
        print("6. Monthly Summary")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.delete_expense()
        elif choice == "4":
            tracker.total_spending()
        elif choice == "5":
            tracker.filter_by_category()
        elif choice == "6":
            tracker.monthly_summary()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
