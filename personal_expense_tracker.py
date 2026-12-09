
print(" PERSONAL EXPENSE TRACKER ")

expenses = []

while True:

    print("\n1. Add Expense")
    print("2. View All Expense")
    print("3. Update an expense")
    print("4. Delete an expense")
    print("5. Show total spending")
    print("6. Category-wise analysis")
    print("7. Monthly summary")
    print("8. Exit")

    choice = input("Enter Your Choice : ")

    # 1. Add Expense
    if choice == "1":

        print(" Add Expense ")

        date = input("Enter Date (DD-MM-YYYY) : ")
        category = input("Enter Category : ")
        amt = float(input("Enter the Amount : "))
        description = input("Enter Description : ")

    # list to save the expenses
        expense = {
            "date": date,
            "category": category,
            "amt": amt,
            "description": description
        }

        expenses.append(expense)

        print("Expense Added Successfully!")

    # 2. View All Expenses
    elif choice == "2":

        print("Your Expenses ")

        if expenses == []:
            print("No Expenses Found!")

        else:
            for expense in expenses:

                print("Date:", expense["date"])
                print("Category:", expense["category"])
                print("Amount:", expense["amt"])
                print("Description:", expense["description"])
    

    # 3. Update Expense
    elif choice == "3":

        print(" Update Expense ")

        if expenses == []:
            print("No Expense Found")

        else:
            num = int(input("Enter Index no. (0(for first expense), 1(for second expense), 2 and so on...): "))

            if num >= 0 and num < len(expenses):

                expense = expenses[num]

                expense["date"] = input("Enter New Date: ")
                expense["category"] = input("Enter New Category: ")
                expense["amt"] = float(input("Enter New Amount: "))
                expense["description"] = input("Enter New Description: ")

                print("Expense Updated Successfully!")

            else:
                print("Invalid Index!")

    
    elif choice == "4":

        print("---- Delete Expense ----")

        if expenses == []:
            print("No Expense Found!")

        else:
            num = int(input("Enter Index no. to Delete (0, 1, 2...): "))

            if num >= 0 and num < len(expenses):

                expenses.pop(num)

                print("Expense Deleted Successfully!")

            else:
                print("Invalid Index!")



             

    # 8. Exit
    elif choice == "8":

        print("Thank You for Using Personal Expense Tracker!")
        break

    else:
        print("Invalid Choice!")
