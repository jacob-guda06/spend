expenses: list[float] = []


def get_expense() -> None:
    """Adds an expense to the running list of expenses"""
    print("Adding an expense...")
    expense: float = float(input("> "))
    expenses.append(expense)


def get_total_expense() -> float:
    """Gets the total sum of the expenses"""
    total_expenses: float = 0.00
    for expense in expenses:
        total_expenses += expense
    print("Your total expenses so far is...")
    return total_expenses
