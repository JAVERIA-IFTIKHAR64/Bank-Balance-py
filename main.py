def calculate_balance(balance, draw):
    if balance == 0:
        print("No current Balance")

    elif draw > balance:
        print("No sufficient Balance")

    else:
        balance = balance - draw
        print(f"Withdrawal amount = {draw}")
        print(f"Remaining Balance = {balance}")

    return balance   # ✅ VERY IMPORTANT


print('--------MAIN--------')

balance = 0   # ✅ single number, not list

while True:
    print("\n1. Add Balance")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter Amount to Deposit: "))
        balance = balance + amount   # ✅ update balance
        print("Balance Added successfully")

    elif choice == "2":
        draw = float(input("Enter withdraw Amount: "))
        balance = calculate_balance(balance, draw)  # ✅ update balance

    elif choice == "3":
        print(f"Current Balance = {balance}")

    elif choice == "4":
        print("Exit program")
        break

    else:
        print("Invalid choice, try again")