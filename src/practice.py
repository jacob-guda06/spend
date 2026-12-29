expenses: list[dict] = [
    {"category": "food", "amount": 150},
    {"category": "transport", "amount": 50},
    {"category": "shopping", "amount": 400},
]

total_expenses = {}
for expense in expenses:
    category: str = expense["category"]
    total_expenses[category] = total_expenses.get(category, 0) + expense["amount"]

# test
print(total_expenses)
print(expenses)
