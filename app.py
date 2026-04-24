expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append((name, amount))

    elif choice == "2":
        total = 0
        for e in expenses:
            print(e[0], ":", e[1])
            total += e[1]
        print("Total:", total)

    elif choice == "3":
        break
