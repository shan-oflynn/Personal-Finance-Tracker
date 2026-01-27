#!/usr/bin/env python
# coding: utf-8

# In[19]:


# Import all necessary libraries

# Import json to allow saving
import json

# Gives default values to be used if no data is found
balance = 0
total_income = 0
total_expense = 0

# Try to reload previously saved transaction data. If no previous data, create new dictionary
try:
    with open("FinanceTracker.json", "r") as file:
        transactions = json.load(file)
        if not isinstance(transactions, list):
            transactions = []
except (json.JSONDecodeError, FileNotFoundError):
     transactions = []

# Try to reload previously saved balance data, if no previous data, set balance to 0
try:
    with open("Balance.json", "r") as file:
        data = json.load(file)
        if isinstance(data, dict):
            balance = data.get("balance", 0)
            total_income = data.get("total_income", 0)
            total_expense = data.get("total_expense", 0)
            income_category_data = data.get("income_category_data", {"salary" : 0, "gifts" : 0, "investments" : 0})
            expense_category_data = data.get("expense_category_data", {"food" : 0, "transportation" : 0, "rent/housing" : 0,
                                                                       "utitlities" : 0, "medical" : 0, "entertainment/leisure" : 0,
                                                                       "shopping" : 0, "education" : 0, "subscriptions/memberships" : 0,
                                                                       "miscellaneous" : 0})
                                            
except (FileNotFoundError, json.JSONDecodeError):
    pass

    
# Creates a list of income categories
income_categories = [
    "salary",
    "gifts",
    "investments"
]

expense_categories = [
    "food",
    "transportation",
    "rent/housing",
    "utilities",
    "medical",
    "entertainment/leisure",
    "shopping",
    "education",
    "subscriptions/memberships",
    "miscellaneous"
]

# Creates a dictionary to store income category data with categories of income
income_category_data = {
    "salary" : 0,
    "gifts" : 0,
    "investments" : 0
}

# Creates a dictionary to store expense category data with categories of expenses
expense_category_data = {
    "food" : 0,
    "transportation" : 0, 
    "rent/housing" : 0, 
    "utilities" : 0, 
    "medical" : 0,
    "entertainment/leisure" : 0,
    "shopping" : 0 ,
    "education" : 0,
    "subscriptions/memberships" : 0,
    "miscellaneous" : 0
}
     
    


# In[20]:


# Updates the saved balance
def update_balance(trans_type, amount, category = None):
    global balance, total_income, total_expense # allows us to keep track of balance, income, and expense as it updates
    global income_category_data, expense_category_data # allows us to keep track of income and expenses as they are updated
    
    # Logs amount under total_income if income
    if trans_type == "income":
        balance += amount
        total_income += amount
        if category:
            income_category_data[category] += amount

    # Logs amount under total_expense if expense    
    elif trans_type == "expense":
        balance -= amount
        total_expense += amount
        if category:
            expense_category_data[category] += amount

# Saves the updated balance for future usage
def save_balance():
    data = {
        "balance" : balance, 
        "total_income" : total_income,
        "total_expense" : total_expense,
        "income_category_data" : income_category_data,
        "expense_category_data" : expense_category_data
    
    }
    with open("Balance.json", "w") as saved_balance:
        json.dump(data, saved_balance, indent = 4)


# In[4]:


def view_balance():
    print(balance)


# In[21]:


def log_transaction(transaction):

    # Appends new transaction to prior list of transactions
    transactions.append(transaction)
    
    with open("FinanceTracker.json", "w") as saved_FinanceTracker:
        json.dump(transactions, saved_FinanceTracker, indent = 4)

    print("Transaction saved successfully.")


# In[22]:


def add_transaction():
    # Define global variables
    global income_category_data, expense_category_data
    global income_categories, expense_categories

    
    # Ask for date, description, and category of transaction
    date = input("Please enter the date of this transaction.")
    description = input("Please enter the description of this transaction.")

    # Ask user whether transaction is an income or expense
    while True:    
        trans_type = input("Please enter whether this was an income or expense").lower().strip()
        if trans_type in ['income','expense']:
            break
        else:
            print("Invalid input. Please enter income or expense")

    # Give category list based on whether transaction type was income or expense
    if trans_type == "income":
        print("Please select category:")
        for i, category in enumerate(income_categories, 1):
            print(f" {i} : {category}")
        choice = int(input("Input the number of correct category."))
        category = income_categories[choice - 1]
    elif trans_type == "expense":
        print("Please select category:")
        for i, category in enumerate(expense_categories, 1):
            print(f" {i} : {category}")
        choice = int(input("Input the number of correct cateogory."))
        category = expense_categories[choice - 1]
            
    # Ask user for transaction amount 
    while True:
        try:
            amount = float(input("Please enter the transaction amount. Leave amount as a positive number."))
            if amount <= 0: 
                print("Enter a positive number. Expenses will be subtracted accordingly.")
            else: 
                break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    # Stores the amount in category/transaction type
    if trans_type == "income":
        income_category_data[category] += amount
    elif trans_type == "expense":
        expense_category_data[category] += amount

    # Create the transaction dictionary
    transaction = {
        "date" : date, 
        "description" : description, 
        "category" : category, 
        "type" : trans_type,
        "amount" : amount 
    }

    # Allows user to see what they inputted
    print(transaction)

    # Asks user to review info entered. 
    # If there's an error asks what they want to edit. 
    # If all is correct, saves
    print("Please review the entered information above.")
    while True: 
        yes_or_no = input("Is the information correct?").lower().strip()
        if yes_or_no == "yes":
            log_transaction(transaction)
            update_balance(trans_type, amount, category = None)
            save_balance()
            break
        else: 
            change = input("Select the number you would like to edit? \n1. Date \n2. Description \n 3. Category \n 4. Transaction type \n 5. Amount") 
            changed_value = input("Enter the corrected response.")
            if change == "1":
                transaction['date'] = changed_value
            elif change == "2":
                transaction['description'] = changed_value
            elif change == "3":
                transaction['category'] = changed_value
            elif change == "4":
                transaction['type'] = changed_value
                while True:
                    trans_type = input("Please enter whether this was an income or expense").lower().strip()
                    if trans_type in ['income','expense']:
                        break
                    else:
                        print("Invalid input. Please enter income or expense") 
            elif change == "5":
                transaction['amount'] = changed_value
                while True:
                    try:
                        amount = float(input("Please enter the transaction amount. Leave amount as a positive number."))
                        if amount <= 0: 
                            print("Enter a positive number. Expenses will be subtracted accordingly.")
                        else: 
                            break
                    except ValueError:
                        print("Invalid amount. Please enter a number.")

    # Load existing data in json
    try: 
        with open("FinanceTracker.json", "r") as f:
            transactions = json.load(f)
    except (FileNotFoundError, JSONDecodeError):
        transactions = []

    # Append new transactions
    transactions.append(transaction)

    # Save updated transaction data
    with open("FinanceTracker.json", "w") as f:
        json.dump(transactions, f, indent = 4)
    
    return transaction


# In[23]:


def edit_transaction():

    income_categories = [
        "salary",
        "gifts",
        "investments"
    ]

    expense_categories = [
        "Food",
        "Transportation",
        "Rent/Housing",
        "Utilities",
        "Medical",
        "Entertainment/Leisure",
        "Shopping",
        "Education",
        "Subscriptions/Memberships",
        "Miscellaneous"
    ]

    search_term = input("Please enter a date or description to search for.").lower().strip()

    # Creates a list of all matching dates/descriptions
    matching = [t for t in transactions if search_term in t['date'].lower()
        or search_term in t['description'].lower()]

    # Tells user no matches were found if failure
    if not matching: 
        print("No matches found.")
        return # process ends

    # Prints matching transactions for user to choose from
    print("Matching transactions found:")
    for i, t in enumerate(matching, start = 1):
        print(f"{i}: {t['date']} - {t['description']} - {t['amount']}")

    # Asks user to enter an input of the transaction they wish to edit
    choice = int(input("Please enter the number of the transaction you wish to edit"))-1
    selection = matching[choice]

    # Asks user what part of the transaction they wish to edit
    print("1. Date \n2. Description \n 3. Category \n 4. Transaction type \n 5. Amount")
    edit_input = input("Enter the number of what you would like to edit.")
    if edit_input == "1":
        selection['date'] = input("Enter the corrected date.")
        print("Change has been saved.")
    elif edit_input == "2":
        selection['description'] = input("Enter the corrected description.")
        print("Change has been saved.")
    elif edit_input == "3":
        trans_type = selection['type']
        # Give category list based on whether transaction type was income or expense
        if trans_type == "income":
            print("Please select category:")
            for i, category in enumerate(income_categories, 1):
                print(f" {i} : {category}")
            choice = int(input("Input the number of correct cateogory."))
            selection['category'] = income_categories[choice - 1]
            print("Change has been saved.")
        elif trans_type == "expense":
            print("Please select category:")
            for i, category in enumerate(expense_categories, 1):
                print(f" {i} : {category}")
            choice = int(input("Input the number of correct cateogory."))
            selection['category'] = expense_categories[choice - 1]
            print("Change has been saved.")
    elif edit_input == "4":
        while True:
            trans_type = input("Enter 'income' or 'expense': ").strip().lower()
            if trans_type in ['income', 'expense']:
                selection['type'] = trans_type
                print("Change has been saved.")
                break
            else:
                print("Invalid input. Please enter 'income' or 'expense'.")
    elif edit_input == "5":
        while True:
            try:
                amount = float(input("Enter correct amount. Leave as positive number. Expenses will be subtracted accordingly."))
                if amount > 0: 
                    selection['amount'] = amount
                    print("Change has been saved.")
                    break
                else: 
                    print("Amount must be positive. Expenses will be subtracted accordingly.")
            except ValueError:
                print("Invalid amount. Please enter a number.")

    # Saves the changes to transaction

    # Finds index of original transaction
    index = transactions.index(selection)
    transactions[index] = selection

    # Saves new transaction over original transaction in json
    with open("FinanceTracker.json", "w") as file:
        json.dump(transactions, file, indent = 4)

    # Recalculates the balance
    balance = sum(t['amount'] if t['type'] == "income" else -t['amount']
        for t in transactions)
    with open("Balance.json", "w") as file:
        json.dump(balance, file)
        


# In[24]:


def delete_transaction():
    search_term = input("Please enter a date or description to search for.").lower().strip()

    # Creates a list of all matching dates/descriptions
    matching = [t for t in transactions if search_term in t['date'].lower()
        or search_term in t['description'].lower()]

    # Tells user no matches were found if failure
    if not matching: 
        print("No matches found.")
        return # process ends

    # Prints matching transactions for user to choose from
    print("Matching transactions found:")
    for i, t in enumerate(matching, start = 1):
        print(f"{i}: {t['date']} - {t['description']} - {t['amount']}")

    # Asks user to enter an input of the transaction they wish to edit
    choice = int(input("Please enter the number of the transaction you wish to delete"))-1
    selection = matching[choice]

    # Asks user if they really want to delete the transaction
    yes_or_no = input(f"Do you really wish to delete {selection['date']} - {selection['description']} - {selection['amount']}. Yes or no?").lower().strip()
    if yes_or_no == "yes":
        transactions.remove(selection)
        print("Transaction deleted")
    elif yes_or_no == "no": 
        print("Nothing was deleted.")
    else: 
        print("Please enter yes or no.")

    # Updates the balance
    balance = sum(t['amount'] if t['type'] == 'income' else -t['amount'] for t in transactions)
    with open("Balance.json", "w") as file:
        json.dump(balance, file)


# In[33]:


def view_summary():
    print(f"Total income = {total_income}.")
    print(f"Total expenses = {total_expense}.")
    print(f"Net balance = {balance}.")
    print(f"Number of transactions = {len(transactions)}.")


# In[46]:


from datetime import date

# Get today's date
today = date.today()

def view_report():
    print("===== Full Finance Report =====")
    print(today)

    # Gives totals for income, expense, and balance
    print(f"=== Totals: === \n Total Income: {total_income} \n Total Expenses: {total_expense} \n Balance: {balance}")

    # Gives total number of transactions incurred
    print(f"=== Transaction Counts: === \n Number of transactions: {len(transactions)}") 

    # Gives total number of income and expense transactions
    print(f" Total Income Count: {len([t for t in transactions if t['type'] == 'income'])}")
    print(f" Total Expense Count: {len([t for t in transactions if t['type'] == 'expense'])}")
    
    # Shows the income dictionary in a readable way
    print("=== Income Breakdown ===")
    for category, count in income_category_data.items():
        print(f"{category} : {count}")

    # Shows the expense dictionary in a readable way
    print("=== Expense Breakdown ===")
    for category, count in expense_category_data.items():
        print(f"{category} : {count}")


# In[35]:


# Create menu with options of what to do

print("Welcome to your Personal Finance Tracker. Please select what you would like to do \n1. Add transaction \n2. View Balance \n3. Edit transaction \n4. Delete transaction \n5. View Summary \n6. View Category Report \n7. Exit")

selection = input("Select a number.")


# In[47]:


# If statement to allow user to perform what they selected
if selection == "1":
    add_transaction()
elif selection == "2":
    view_balance()
elif selection == "3":
    edit_transaction()
elif selection == "4":
    delete_transaction()
elif selection == "5": 
    view_summary()
elif selection == "6": 
    view_report()
else:
    print("Have a nice day!")

