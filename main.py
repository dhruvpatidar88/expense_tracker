# Student Expense Management and Budget Tracker
# To run: python main.py

import storage
import validation
import calculations as calc
import report


def set_budget():
    amount = validation.get_amount("Enter budget (Rs.): ")
    storage.set_budget(amount)
    print("Budget saved.")


def add_expense():
    date = validation.get_date()
    category = validation.get_category()
    amount = validation.get_amount("Amount (Rs.): ")
    note = input("Note (optional): ").replace(",", " ")
    exp_id = storage.add_expense(date, category, amount, note)
    print("Expense added, ID =", exp_id)

    budget = storage.get_budget()
    if budget is not None:
        left = calc.remaining_budget(budget, storage.load_expenses())
        if left < 0:
            print("WARNING: You are over budget by Rs.", abs(left))


def delete_expense():
    text = input("Enter the ID to delete: ")
    if not text.isdigit():
        print("ID must be a number.")
        return
    if storage.delete_expense(int(text)):
        print("Deleted.")
    else:
        print("No expense found with this ID.")


def search():
    word = input("Search (category/note/date): ").strip()
    if word == "":
        return
    report.show_expenses(calc.search_expenses(storage.load_expenses(), word))


def main():
    storage.setup_files()
    print("=== STUDENT EXPENSE & BUDGET TRACKER ===")
    while True:
        print("\n1. Set budget")
        print("2. Add expense")
        print("3. View all expenses")
        print("4. Search expenses")
        print("5. Delete expense")
        print("6. Category report")
        print("7. Summary")
        print("0. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            set_budget()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            report.show_expenses(storage.load_expenses())
        elif choice == "4":
            search()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            report.category_report(storage.load_expenses())
        elif choice == "7":
            report.summary(storage.get_budget(), storage.load_expenses())
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")


main()
