from tracker import (
    get_expense,
    get_income,
    get_net_income,
    get_total_expense,
    get_total_income,
)


def display_menu() -> None:
    """Displays the landing menu of the program"""
    print("\n===== Spend =====")
    print("1. Log an expense")
    print("2. Log an income")
    print("3. View report")
    print("4. Quit")
    print("\n")
    print("Spend: What would you like to do today?")


while True:
    display_menu()
    user_input: str = input("> ")

    if user_input == "1":
        get_expense()
    elif user_input == "2":
        get_income()
    elif user_input == "3":
        print(get_total_expense())
        print(get_total_income())
        print(get_net_income())
    elif user_input == "4":
        print("\nSpend: See you again!")
        break
    else:
        print("\nSpend: Invalid input!")
