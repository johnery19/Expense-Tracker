import json
import os

Hope_file = "expenses.json"

expenses = []


def load_expenses():
    if os.path.exists(Hope_file) == False:
        return []

    with open(Hope_file, "r") as file:
        data = json.load(file)
    return data


def save_expenses():
    with open(Hope_file, "w") as file:
        json.dump(expenses, file)


def add_expense():
    amount = float(input("How much did you spend? "))
    category = input("What category is this? (Food, Rent, Fun) ")
    description = input("Add a short description: ")

    new_expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(new_expense)
    print("Expense added!")


def view_expenses():
    if len(expenses) == 0:
        print("You have no expenses yet.")
        return

    print("Here are all your expenses:")
    # count = 1
    for index, expense in enumerate(expenses, start=1):
        # print(str(count) + ". " + expense["category"] + " - $" + str(expense["amount"]) + " - " + expense["description"])
        # count = count + 1
        print(f"{index}. {expense["category"]} - $ {expense["amount"]} - {expense["description"]}")
  


def total_spent():
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    print("Total spent: $" + str(total))


def total_by_category():
    if len(expenses) == 0:
        print("You have no expenses yet.")
        return

    categories = {}
    for expense in expenses:
        people = expense["category"]
        amount = expense["amount"]

        if people in categories:
            categories[people] = categories[people] + amount
        else:
            categories[people] = amount

    print("Spending by category:")
    for people in categories:
        print(people + ": $" + str(categories[people]))
  


def delete_expense():
    view_expenses()
    if len(expenses) == 0:
        return

    number = int(input("Which number do you want to delete? "))
    index = number - 1

    if index >= 0 and index < len(expenses):
        removed = expenses.pop(index)
        print("Deleted: " + removed["category"] + " - $" + str(removed["amount"]))
    else:
        print("That number does not exist.")
    print("")


def show_menu():
    print("Expense Tracker ")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. See total spending")
    print("4. See spending by category")
    print("5. Delete an expense")
    print("6. Quit")


def main():
    global expenses
    expenses = load_expenses()

    running = True
    while running:
        show_menu()
        choice = input("Pick an option (1-6): ")

        if choice == "1":
            add_expense()
            save_expenses()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_spent()
        elif choice == "4":
            total_by_category()
        elif choice == "5":
            delete_expense()
            save_expenses()
        elif choice == "6":
            save_expenses()
            print("Goodbye!")
            running = False
        else:
            print("Please choose a number from 1 to 6.")
            print("")


main()
