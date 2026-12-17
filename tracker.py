# Expense Tracker - Installment 6: every job a function
# Made by: Frenz Louis C. Bautista
 
 
def print_banner():
    print("========================================")
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("========================================")
 
 
def print_menu():
    print("")
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")
    print("")
 
 
def print_footer(name):
    print(f"Goodbye, {name}!")
    print("----------------------------------------")
    print("Made by: Frenz Louis C. Bautista  |  Installment 6")
    print("========================================")
 
 
def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)
 
 
def size_message(amount):
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."
 
 
def add_expense(expenses):
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print("  " + size_message(amount))

def show_expenses(expenses):
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
            number += 1
 
 
def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
 
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
 
    print(f"  Expenses: \t{count}")
    print(f"  Subtotal: \t${subtotal:.1f}")
    print(f"  Tax ({tax_percent:.1f}%): \t${tax:.1f}")
    print(f"  Grand total: \t${grand_total:.1f}")
 
    if grand_total > budget:
        print(f"  Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.90:
        print(f"  Careful: only ${budget - grand_total:.2f} left.")
    else:
        print(f"  Within budget. ${budget - grand_total:.2f} left.")
 
 
def main():
    print_banner()
 
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")
 
    expenses = []
 
    while True:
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
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")
 
 
main()

