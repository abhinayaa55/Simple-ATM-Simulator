"""Mini project: Simple PIN-based ATM simulator."""

PIN = "1234"
balance = 5000.00

def check_balance():
    print(f"Available balance: ₹{balance:.2f}")

def deposit():
    global balance
    try:
        amount = float(input("Enter amount to deposit: ₹"))
        if amount <= 0:
            print("Amount must be greater than zero.")
        else:
            balance += amount
            print(f"Deposit successful. New balance: ₹{balance:.2f}")
    except ValueError:
        print("Please enter a valid amount.")

def withdraw():
    global balance
    try:
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("Amount must be greater than zero.")
        elif amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            print(f"Please collect your cash. New balance: ₹{balance:.2f}")
    except ValueError:
        print("Please enter a valid amount.")

def main():
    print("=== Simple ATM Simulator ===")
    for attempt in range(3):
        entered_pin = input("Enter your 4-digit PIN: ")
        if entered_pin == PIN:
            print("Login successful.")
            break
        print("Incorrect PIN.")
    else:
        print("Too many incorrect attempts. Exiting.")
        return

    while True:
        print("\n1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
