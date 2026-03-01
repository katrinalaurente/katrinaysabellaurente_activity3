LaurenteBalance = 1000
LaurenteIsActive = True

print("------------------------------")
print("             ATM              ")
print("------------------------------")

while LaurenteIsActive:
    print("\n--- MAIN MENU ---")
    print("1. View Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    LaurenteChoice = input("Please select (1-4): ")

    if LaurenteChoice == '1':
        print(f"Current Balance: ₱{LaurenteBalance}")

    elif LaurenteChoice == '2':
        LaurenteDeposit = int(input("Enter amount to deposit: "))
        if LaurenteDeposit <= 0:
            print("Error: Invalid Amount.")
        else:
            LaurenteBalance = LaurenteBalance + LaurenteDeposit
            print(f"Success! ₱{LaurenteDeposit} added.")

    elif LaurenteChoice == '3':
        LaurenteWithdraw = int(input("Enter amount to withdraw: "))
        if LaurenteWithdraw <= 0:
            print("Error: Invalid Amount.")
        elif LaurenteWithdraw < 20:
            print("Error: Minimum withdrawal amount is ₱20.")
        elif LaurenteWithdraw > LaurenteBalance:
            print("Error: Insufficient funds!")
        else:
            LaurenteBalance = LaurenteBalance - LaurenteWithdraw
            print(f"Success! ₱{LaurenteWithdraw} withdrawn.")

    elif LaurenteChoice == '4':
        print("Thank you!")
        LaurenteIsActive = False

    else:
        print("Invalid choice. Please try again.")