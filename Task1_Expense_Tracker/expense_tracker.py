
import csv
import os
from datetime import datetime
from collections import defaultdict

CSV_FILE = "expenses.csv"

FIELDS = ["date", "amount", "category", "description"]


def create_file():
    """Create CSV file if it does not exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    create_file()
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def add_expense():
    print("\n--- Add New Expense ---")

    try:
        amount = float(input("Enter amount: ₹"))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    category = input("Enter category (Food/Travel/Shopping/etc.): ").strip()
    description = input("Enter description: ").strip()
    date_text = input("Enter date (YYYY-MM-DD), or press Enter for today: ").strip()

    if not category or not description:
        print("Category and description cannot be empty.")
        return

    if not date_text:
        date_text = datetime.today().strftime("%Y-%m-%d")

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow({
            "date": date_text,
            "amount": f"{amount:.2f}",
            "category": category,
            "description": description
        })

    print("Expense saved successfully!")


def view_expenses(expenses=None):
    if expenses is None:
        expenses = load_expenses()

    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    print("-" * 75)
    print(f"{'Date':<13}{'Amount':<12}{'Category':<18}{'Description'}")
    print("-" * 75)

    for item in expenses:
        print(
            f"{item['date']:<13}"
            f"₹{float(item['amount']):<11.2f}"
            f"{item['category']:<18}"
            f"{item['description']}"
        )

    print("-" * 75)


def filter_by_category():
    category = input("Enter category to search: ").strip().lower()

    expenses = [
        item for item in load_expenses()
        if item["category"].lower() == category
    ]

    view_expenses(expenses)


def filter_by_date_range():
    try:
        start = datetime.strptime(
            input("Start date (YYYY-MM-DD): ").strip(), "%Y-%m-%d"
        ).date()

        end = datetime.strptime(
            input("End date (YYYY-MM-DD): ").strip(), "%Y-%m-%d"
        ).date()

        if start > end:
            print("Start date cannot be after end date.")
            return

        expenses = []

        for item in load_expenses():
            expense_date = datetime.strptime(
                item["date"], "%Y-%m-%d"
            ).date()

            if start <= expense_date <= end:
                expenses.append(item)

        view_expenses(expenses)

    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")


def monthly_summary():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format.")
        return

    totals = defaultdict(float)

    for item in load_expenses():
        if item["date"].startswith(month):
            totals[item["category"]] += float(item["amount"])

    if not totals:
        print("No expenses found for this month.")
        return

    grand_total = sum(totals.values())

    print(f"\n--- Expense Summary: {month} ---")

    for category, amount in sorted(totals.items()):
        percentage = (amount / grand_total) * 100
        print(
            f"{category:<18} ₹{amount:>10.2f} "
            f"({percentage:.2f}%)"
        )

    print("-" * 45)
    print(f"Total Spending: ₹{grand_total:.2f}")


def main():
    create_file()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Filter by Date Range")
        print("5. Monthly Spending Summary")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_by_category()
        elif choice == "4":
            filter_by_date_range()
        elif choice == "5":
            monthly_summary()
        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
