from datetime import datetime
import csv

list_expenses = []
list_budget = []
expense = {}
budget = {}

def f_addExpense():
    #print("Function to add an expense")
    date = any
    category = ""
    amount = 0.0
    description = ""

    while True:
        try:
            date = input("Enter the date of the expense (YYYY-MM-DD): ")
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            date = input("Invalid date format. Enter the date (YYYY-MM-DD): ")
    
    while True:
        category = input("Enter the category of the expense (e.g., Food, Travel): ").strip()
        if category.lower() in ["food", "travel"]:
            category = category.lower()
            break
        print("Invalid category. Please enter 'Food' or 'Travel'.")
    
    while True:
        try:
            amount = float(input("Enter the amount spent: "))
            if amount > 0:
                break
            print("Amount must be positive. Please enter a valid amount.")
        except ValueError:
            print("Invalid amount. Please enter a valid number.")
    
   
    description = input("Enter a brief description of the expense: ")
    
    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    list_expenses.append(expense)
    print("Expense added successfully!")

def f_viewExpenses():
    #print("Function to view expenses")
    if not list_expenses:
        print("No expenses recorded yet.")
        return

    print("\n" + "="*60)
    print("EXPENSE REPORT")
    print("="*60)

    for idx, exp in enumerate(list_expenses, 1):
        # Validate required fields
        if not all(key in exp for key in ["date", "category", "amount", "description"]):
            print(f"\n[Entry {idx}] ⚠️ Incomplete entry - skipping")
            continue
        
        print(f"\n[Entry {idx}]")
        print(f"  Date:        {exp['date']}")
        print(f"  Category:    {exp['category']}")
        print(f"  Amount:      ${exp['amount']:.2f}")
        print(f"  Description: {exp['description']}")

    print("\n" + "="*60)

def f_totalExpensesRecorded(month):
    #print(f"Function to calculate total expenses for {month}")
    total = sum(exp['amount'] for exp in list_expenses 
                if 'amount' in exp and exp['date'].startswith(f"{month}"))
    #print(f"Total Expenses for {month}: ${total:.2f}")
    return total


def f_trackBudget():   
    #print("Function to track budget")
    date = any
    amount_budget = 0.0

    while True:
        try:
            date = input("Enter the date of the budget (YYYY-MM): ")
            datetime.strptime(date, "%Y-%m")
            break
        except ValueError:
            date = input("Invalid date format. Enter the date (YYYY-MM): ")

    while True:
        try:
            amount_budget = float(input("Enter the amount spent: "))
            if amount_budget > 0:
                break
            print("Amount must be positive. Please enter a valid amount.")
        except ValueError:
            print("Invalid amount. Please enter a valid number.")
    
    budget = {
        "date": date,        
        "amount_budget": amount_budget,        
    }
    
    # Check if budget for this month already exists
    existing_budget = next((b for b in list_budget if b["date"] == date), None)

    if existing_budget:
        confirm = input(f"Budget for {date} already exists (${existing_budget['amount_budget']:.2f}). Replace it? (yes/no): ").strip().lower()
        if confirm != "yes":            
            return
        existing_budget.update(budget)
    else:
        list_budget.append(budget)
            
    total_expense = f_totalExpensesRecorded(date)    
    #print("budget processed successfully!")

    if amount_budget < total_expense:
        print(f"⚠️ Warning: You have exceeded your budget for {date}! - You are over by ${total_expense - amount_budget:.2f}.")
    else:
        print(f"✅ You are within your budget for {date} - You have {amount_budget - total_expense} left for the month.")



def f_saveExpenses():
    print("Function to save expenses to a file")
    filename = "file/expenses.csv"
    try:
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ["date", "category", "amount", "description"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(list_expenses)
        print(f"Expenses saved to {filename} successfully!")
    except Exception as e:
        print(f"Error saving expenses: {e}")

def f_loadExpenses():
    print("Function to load expenses from a file")
    filename = "file/expenses.csv"
    try:
        with open(filename, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                row['amount'] = float(row['amount'])  # Convert amount back to float
                list_expenses.append(row)
    except Exception as e:
        print(f"Error loading expenses: {e}")

def f_Exit():
    print("Exiting the expense tracker")
        
def f_Menu():    
    print("1. Add Expense")
    print("2. View Expenses")    
    print("3. Track Budget")
    print("4. Save Expenses")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ").strip()
        
    if choice == "1":
        f_addExpense()
    elif choice == "2":
        f_viewExpenses()   
    elif choice == "3":
        f_trackBudget()
    elif choice == "4":
        f_saveExpenses()
    elif choice == "5":
        f_Exit()
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")


def main():
    f_loadExpenses()
    while True:
        f_Menu()
        continue_choice = input("\nDo you want to continue? (yes/no): ").strip().lower()
        if continue_choice != "yes":
            f_saveExpenses()
            break

if __name__ == "__main__":
    main()