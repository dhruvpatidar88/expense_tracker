# calculations.py - totals, remaining budget and category analysis


def total_expenses(expenses):
    total = 0
    for e in expenses:
        total += e.amount
    return round(total, 2)


def remaining_budget(budget, expenses):
    return round(budget - total_expenses(expenses), 2)


def category_totals(expenses):
    totals = {}
    for e in expenses:
        cat = e.category
        totals[cat] = totals.get(cat, 0) + e.amount
    return totals


def highest_category(expenses):
    totals = category_totals(expenses)
    if len(totals) == 0:
        return None, 0
    best = max(totals, key=totals.get)
    return best, totals[best]


def budget_status(budget, expenses):
    used = total_expenses(expenses) / budget * 100
    if used > 100:
        return "Over budget!"
    elif used >= 80:
        return "Warning: more than 80% of the budget is used"
    return "On track"


def search_expenses(expenses, word):
    result = []
    for e in expenses:
        if e.matches(word):
            result.append(e)
    return result
