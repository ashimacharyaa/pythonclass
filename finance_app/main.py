from repositoriess.expense_repository import ExpenseRepositories
from servicess.expense_service import ExpenseService

repository = ExpenseRepositories()

service = ExpenseService(repository)

service.add_expenses("Food",500,"Personal")
service.add_expenses("Internet",1200,"Utilitles")

expenses = service.get_expense()

for expense in expenses:
    print(
        expense.title,
        expense.amount,
        expense.category
    )

