def enhanced_atm_simulation():
    # Default PIN and balance
    default_pin = "1234"
    balance = 1000.00
    transaction_history = []
    
    print("=== Welcome to the Enhanced ATM Simulation ===")
    
    # PIN verification with retry option
    attempts = 0
    max_attempts = 3
    
    while attempts < max_attempts:
        pin = input("\nPlease enter your 4-digit PIN: ")
        
        # If PIN is incorrect, use continue to retry
        if pin != default_pin:
            attempts += 1
            remaining_attempts = max_attempts - attempts
            if remaining_attempts > 0:
                print(f"Invalid PIN. You have {remaining_attempts} attempt(s) remaining.")
                continue
            else:
                print("Too many incorrect attempts. Your card has been blocked.")
                return
        else:
            print("PIN accepted. Welcome!")
            break
    
    # Main ATM menu loop
    while True:
        print("\n" + "=" * 35)
        print("ENHANCED ATM MENU")
        print("=" * 35)
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Transaction History")
        print("5. Exit")
        print("=" * 35)
        
        choice = input("Please select an option (1-5): ")
        
        # Option 1: Check Balance
        if choice == "1":
            print(f"\nYour current balance is: ${balance:.2f}")
            transaction_history.append("Balance Check")
        
        # Option 2: Deposit Money
        elif choice == "2":
            try:
                amount = float(input("\nEnter amount to deposit: $"))
                if amount <= 0:
                    print("Please enter a positive amount.")
                else:
                    balance += amount
                    transaction_history.append(f"Deposited: ${amount:.2f}")
                    print(f"Successfully deposited ${amount:.2f}")
                    print(f"Your new balance is: ${balance:.2f}")
            except ValueError:
                print("Please enter a valid amount.")
        
        # Option 3: Withdraw Money
        elif choice == "3":
            try:
                amount = float(input("\nEnter amount to withdraw: $"))
                
                # Prevent withdrawal greater than balance using if condition
                if amount <= 0:
                    print("Please enter a positive amount.")
                elif amount > balance:
                    print("Insufficient funds. Withdrawal amount exceeds your balance.")
                    print(f"Your current balance is: ${balance:.2f}")
                else:
                    balance -= amount
                    transaction_history.append(f"Withdrew: ${amount:.2f}")
                    print(f"Successfully withdrew ${amount:.2f}")
                    print(f"Your new balance is: ${balance:.2f}")
            except ValueError:
                print("Please enter a valid amount.")
        
        # Option 4: View Transaction History
        elif choice == "4":
            print("\n" + "=" * 25)
            print("TRANSACTION HISTORY")
            print("=" * 25)
            if not transaction_history:
                print("No transactions yet.")
            else:
                for i, transaction in enumerate(transaction_history, 1):
                    print(f"{i}. {transaction}")
        
        # Option 5: Exit
        elif choice == "5":
            print("\nThank you for using our ATM. Goodbye!")
            break
        
        # Invalid option
        else:
            print("Invalid selection. Please choose a valid option (1-5).")
        
        # Ask if user wants to perform another transaction
        if choice != "5":
            another = input("\nWould you like to perform another transaction? (y/n): ").lower()
            if another != 'y':
                print("\nThank you for using our ATM. Goodbye!")
                break

# Run the enhanced ATM simulation
if __name__ == "__main__":
    enhanced_atm_simulation()