# Expense Tracker

A simple command-line expense tracker written in Python. It lets you record what you spend, see where your money goes, and keeps your data saved between sessions.

## Features

- Add an expense with an amount, category, and short description
- View all saved expenses in a numbered list
- See your total spending
- See spending grouped by category
- Delete an expense by its number
- Automatically saves to a local file, so nothing is lost when you close the program



## Usage

When you start the program, you will see this menu:

```
Expense Tracker
1. Add an expense
2. View all expenses
3. See total spending
4. See spending by category
5. Delete an expense
6. Quit
Pick an option (1-6):
```

Type the number of the option you want and press Enter.

### Example

```
Pick an option (1-6): 1
How much did you spend? 25.50
What category is this? (Food, Rent, Fun) Food
Add a short description: Lunch
Expense added!

Pick an option (1-6): 2
Here are all your expenses:
1. Food - $ 25.5 - Lunch
```

## Data Storage

Your expenses are stored in a file called `expenses.json`, created in the same folder as the program the first time you add an expense. The file is updated each time you add or delete an expense, and when you quit.

Example of the saved data:

```json
[
    {
        "amount": 25.5,
        "category": "Food",
        "description": "Lunch"
    }
]
```

## Project Structure

```
├── expense_tracker.py   # Main program
├── expenses.json        # Saved expenses (created automatically)
└── README.md
```

