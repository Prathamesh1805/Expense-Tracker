name = input("Enter your name: ")

list_of_expense ={
    "date": "0/0/0000",
    "category": "food",
    "expense": 0.0
}
list_of_expenses = []

def add_expense():
    date = input("enter the date (DD/MM/YYYY): ")
    category = input("enter the category of expense: ") 
    expense = float(input("enter the expense amount: "))

    list_of_expense["date"] = date
    list_of_expense["category"] = category
    list_of_expense["expense"] = expense

    list_of_expenses.append(list_of_expense)

    print("Expense added successfully.")

def view_expenses():
    if not list_of_expenses:
        print("No expenses recorded.")
    else:
        print("Your expenses are:", list_of_expenses)

def save_in_file():
    with open("expenses.txt","w") as file:
        for list_of_expense in list_of_expenses:
            expense = f"{list_of_expense['date']}, {list_of_expense['category']}, {list_of_expense['expense']}"
        file.write(str(expense + "\n" ))

def load_from_file():
    with open("expenses.txt","r") as file:
       for line in file:
            list_of_expenses.append(float(line.strip()))

        
while True:
    print("welcome to Expense Tracker Mr/Ms.", name)
    print("1 . Add Expenses")
    print("2 . View Expenses")
    print("3 . Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_expense()
    elif choice == 2:
        view_expenses()
    elif choice == 3:
        print("Exiting the Expense Tracker , GoodBye!", name)
        break
    else :
        print("Invalid Choice. Please Try Again.")