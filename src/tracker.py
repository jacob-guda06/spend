expenses: list[float] = []
incomes: list[float] = []


# Log Expenses
def get_expense() -> None:
    """Adds an expense to the running list of expenses"""
    print("Adding an expense...")
    amount: float = float(input("> "))
    expenses.append(amount)


def get_total_expense() -> float:
    """Gets the total sum of the expenses"""
    total_expenses: float = 0.00
    for expense in expenses:
        total_expenses += expense
    print("Your total expenses so far is...")
    return total_expenses


# Log Incomes
def get_income() -> None:
    """Adds an income to the running list of expenses"""
    print("Adding an income...")
    amount: float = float(input("> "))
    incomes.append(amount)


def get_total_income() -> float:
    """Gets the total sum of the incomes"""
    total_incomes: float = 0.00
    for income in incomes:
        total_incomes += income
    print("Your total incomes so far is...")
    return total_incomes


# Get total net income
def get_net_income() -> float:
    """Gets the total net income by taking into account expenses"""
    total_incomes: float = get_total_income()
    total_expenses: float = get_total_expense()
    print("Your net income is...")
    return total_incomes - total_expenses
