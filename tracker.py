# Installment 6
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
    print("Made by: Clark Spencer O. Crisostomo | Installment 6")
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


def add_expense(expenses):
    """Ask for an expense and append its record to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))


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

            print(f" {count}. {item} ({category}):\t${amount:.1f}")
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
    print(f" Subtotal:\t${subtotal:.1f}")
    print(f" Tax ({tax_percent:.1f}%):\t${tax:.1f}")
    print(f" Grand total:\t${total:.1f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.1f}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left:.1f} left.")
    else:
        print(f"Within budget. ${left:.1f} left.")


def main():
    """Run the setup and repeat the menu until option 4."""
    expenses = []

    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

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