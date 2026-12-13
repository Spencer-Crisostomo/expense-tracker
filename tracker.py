# Installment 7
# Author: Clark Spencer O. Crisostomo
# Description: Expense tracker using functions and records.


def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print("\t EXPENSE TRACKER")
    print("\tTrack Your Expenses!")
    print("=" * 40)


def print_menu():
    """Display the available menu options."""
    print("\nMAIN MENU")
    print(" [1] Add an expense")
    print(" [2] View all expenses")
    print(" [3] Show total spent")
    print(" [4] Exit")


def print_footer(name):
    """Display the goodbye message and author footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Clark Spencer O. Crisostomo | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the message for the expense amount."""
    if amount > 200:
        return " Huge expense - are you sure?"
    elif amount > 100:
        return " Big expense."
    elif amount > 50:
        return " Moderate expense."
    else:
        return " Small expense."

def ask_number(prompt):
    """Ask repeatedly until the user enters a number."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a number, e.g. 4.50")

def load_expenses():
    """Load saved expense records and return the list."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                item, amount, category = line.split(",")

                expense = {
                    "item": item,
                    "amount": float(amount),
                    "category": category
                }

                expenses.append(expense)

        print(f"Loaded {len(expenses)} saved expenses.")
        

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses

def save_expenses(expenses):
    """Rewrite the data file with every expense record."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]

            file.write(f"{item},{amount},{category}\n")

def add_expense(expenses):
    """Clean and add an expense, then save the updated list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))

    save_expenses(expenses)


def show_expenses(expenses):
    """Display every expense with its number."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        count = 1

        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]

            print(f" {count}. {item} ({category}):\t${amount:.2f}")
            count += 1


def show_total(expenses, tax_percent, budget):
    """Display the expense totals and budget verdict."""
    subtotal = 0

    for expense in expenses:
        subtotal += expense["amount"]

    count = len(expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f" Expenses:\t{count}")
    print(f" Subtotal:\t${subtotal:.2f}")
    print(f" Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f" Grand total:\t${total:.2f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


def main():
    """Load saved expenses and run the interactive tracker."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("Please choose 1, 2, 3 or 4.")


main()