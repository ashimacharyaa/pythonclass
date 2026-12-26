#connects models, validation and repositories

from modelss.expense import Expense
from utilss.validators import validate_amount

class ExpenseService:

    def __init__(self, repository): #dependency injection
        self.repository = repository

    def add_expenses(self, title, amount, category):
        validate_amount(amount)

        expense = Expense(title, amount, category)

        self.repository.save(expense)# we already called in expense repository about self

        return expense

    def get_expense(self):
        return self.repository.get_all()

    