# report.py - everything that is printed as a table or report
import calculations as calc


def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses found.")
        return
    print("\nID   Date        Category    Amount   Note")
    print("-" * 50)
    for e in expenses:
        print(e)


def category_report(expenses):
    totals = calc.category_totals(expenses)
    if len(totals) == 0:
        print("No expenses yet.")
        return
    total = calc.total_expenses(expenses)
    print("\nCategory-wise spending")
    print("-" * 35)
    for cat in totals:
        print("{:<10} Rs. {:>8.2f}  ({:.1f}%)".format(cat, totals[cat], totals[cat] / total * 100))
    name, amount = calc.highest_category(expenses)
    print("\nHighest spending:", name, "- Rs.", amount)


def summary(budget, expenses):
    print("\n----- SUMMARY -----")
    if budget is None:
        print("Budget is not set yet.")
        print("Total expenses: Rs.", calc.total_expenses(expenses))
        return
    print("Budget          : Rs.", budget)
    print("Total expenses  : Rs.", calc.total_expenses(expenses))
    print("Remaining budget: Rs.", calc.remaining_budget(budget, expenses))
    print("Status          :", calc.budget_status(budget, expenses))
    name, amount = calc.highest_category(expenses)
    if name:
        print("Top category    :", name, "(Rs.", amount, ")")
