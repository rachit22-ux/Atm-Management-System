print("=== ATM ===")

name = input("Name: ")
pin = input("Set PIN: ")
balance = int(input("Balance: "))

# Login
if input("Enter PIN: ") != pin:
    print("Wrong PIN!")
else:
    while True:
        print("\n1.Balance  2.Deposit  3.Withdraw  4.Exit")
        ch = input("Choice: ")

        if ch == "1":
            print("Balance:", balance)

        elif ch == "2":
            amt = int(input("Amount: "))
            balance += amt
            print("Deposited!")

        elif ch == "3":
            amt = int(input("Amount: "))
            if amt > balance:
                print("No balance!")
            else:
                balance -= amt
                print("Take cash")

        elif ch == "4":
            print("Thank you!")
            break

        else:
            print("Wrong choice!")
