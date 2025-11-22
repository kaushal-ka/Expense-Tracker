# Expense Tracker Project

expensesList = []  # list of all expensesList in form of dictionaries
print("Welcome to Expense Tracker: ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total kharcha")
    print("4. Exit")

    choice = int(input("Enter your choice: "))
    # 1. Add Expense
    if (choice==1):
        date = input("kis date par kharcha kiya tha?: ")
        category = input("kis type ka kharcha kiya? (Food, Travel, Makeup, Books): ")
        description = input("Aur detail dedo kharcha ke baare mein: ")
        amount = float(input("Enter the amount spent: "))

        expense = {
            "date": date, 
            "category": category, 
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print(" \n Done bro. Expense is added successfully!")

    # 2. View All Expenses
    elif (choice==2):
        if( len(expensesList)==0):
            print("No Expenses Added. Jao pehle kharcha karo")
        else:
            print("===== Ye raha apka sara kharcha =====")
            count = 1

            for eachkharcha in expensesList:
                print(f"Kharcha Number {count} -> {eachkharcha["date"]}, {eachkharcha["category"]}, {eachkharcha["description"]}, {eachkharcha["amount"]}")
                count= count+1

    # 3. View Total Spending
    elif(choice == 3):
        total= 0
        for eachkharcha in expensesList:
            total = total + eachkharcha["amount"]
        
        print("\n TOTAL KHARCHA = ", total)

    # 4. EXIT
    elif(choice == 4):
        print("Dhanyabaad apne humara system use kiya")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN!")
