# expense.py - the Expense class (one object = one expense)


class Expense:
    def __init__(self, exp_id, date, category, amount, note):
        self.id = exp_id
        self.date = date
        self.category = category
        self.amount = amount
        self.note = note

    def to_row(self):
        # values in the same order as the columns of expenses.csv
        return [self.id, self.date, self.category, self.amount, self.note]

    def matches(self, word):
        # True if the word is found in the category, note or date
        word = word.lower()
        return (word in self.category.lower() or word in self.note.lower()
                or word in self.date)

    def __str__(self):
        return "{:<4} {:<11} {:<10} {:>8.2f}   {}".format(
            self.id, self.date, self.category, self.amount, self.note)
