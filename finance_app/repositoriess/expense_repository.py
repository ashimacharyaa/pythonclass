class ExpenseRepositories:

    def __init__(self):
        self.expenses = []

    def save(self, expense):
        self.expenses.append(expense)

    def get_all(self):
        return self.expenses