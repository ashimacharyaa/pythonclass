def validate_amount(amount):

    if amount <= 0:
        raise ValueError("Expense Must Be Positive")

    return True