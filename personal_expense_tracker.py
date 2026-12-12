
import csv
from datetime import datetime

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
            num = int(input("Enter Index no. (0, 1, 2...): "))

            if num >= 0 and num < len(expenses):

                expense = expenses[num]

                expense["date"] = input("Enter New Date: ")
                expense["category"] = input("Enter New Category: ")
                expense["amt"] = float(input("Enter New Amount: "))
                expense["description"] = input("Enter New Description: ")

                print("Expense Updated Successfully!")

            else:
                print("Invalid Index!")

    # 4. Delete Expense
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

    # 5. Show Total Spending
    elif choice == "5":

        total = 0

        for expense in expenses:
            total = total + expense['amt']

        print("Sum of all expenses:", total)

    # 6. Category-wise Analysis
    elif choice == "6":

        print("Category-wise total")

        category_total = {}

        for expense in expenses:

            category = expense['category']
            amt = expense['amt']

            if category in category_total:
                category_total[category] += amt
            else:
                category_total[category] = amt

        print(category_total)

    # 7. Monthly Summary
    elif choice == "7":

        print("Monthly Spending Summary")

        monthly_total = {}

        for expense in expenses:

            date = datetime.strptime(
                expense['date'], "%d-%m-%Y"
            )

            month = date.strftime("%B %Y")
            amt = expense['amt']

            if month in monthly_total:
                monthly_total[month] += amt
            else:
                monthly_total[month] = amt

        if monthly_total == {}:
            print("No Expenses Found!")

        else:
            for month, total in monthly_total.items():
                print(month, ":", total)

    # 8. Exit and Create CSV File
    elif choice == "8":

        with open("Personal Expense Tracker.csv", "w", newline="") as f:

            writer = csv.DictWriter(
                f,
                fieldnames=["date", "category", "amt", "description"]
            )

            writer.writeheader()
            writer.writerows(expenses)

        print("Personal Expense File Created Successfully!")

        break

    else:
        print("Invalid Choice.")
