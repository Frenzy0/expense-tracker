# Expense Tracker - Installment 7: remembers and never crashes
# Made by: Frenz Louis C. Bautista
 
 
def print_banner():
    """Print the welcome banner."""
    print("========================================")
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("========================================")
 
 
def print_menu():
    """Print the main menu."""
    print("")
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")
    print("")
 
 
def print_footer(name):
    """Say goodbye and print the footer."""
    print(f"Goodbye, {name}!")
    print("----------------------------------------")
    print("Made by: Frenz Louis C. Bautista  |  Installment 7")
    print("========================================")
 
 
def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")
 
 
def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * (tax_percent / 100)
 
 
def size_message(amount):
    """Return the message that matches the size of the amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."
 
 
def load_expenses():
    """Read the saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue
                parts = line.strip().split(",")
                expense = {"item": parts[0], "amount": float(parts[1]), "category": parts[2]}
                expenses.append(expense)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses
 
 
def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")
 
 
def add_expense(expenses):
    """Ask for one expense, add it to the list and save the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print("  " + size_message(amount))
    save_expenses(expenses)
 
 
def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
            number += 1
 
 
def show_total(expenses, tax_percent, budget):
    """Print the count, the totals and the budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
 
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
 
    print(f"  Expenses: \t{count}")
    print(f"  Subtotal: \t${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%): \t${tax:.2f}")
    print(f"  Grand total: \t${grand_total:.2f}")
 
    if grand_total > budget:
        print(f"  Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.90:
        print(f"  Careful: only ${budget - grand_total:.2f} left.")
    else:
        print(f"  Within budget. ${budget - grand_total:.2f} left.")
 
 
def main():
    """Run the expense tracker."""
    print_banner()
    expenses = load_expenses()
 
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")
 
    while True:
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
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")
 
 
main()
