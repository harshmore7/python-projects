def restaurant_billing_system():
    # Dictionary to store menu items and their prices
    menu = {
        "burger": 8.99,
        "pizza": 12.99,
        "pasta": 10.99,
        "salad": 7.99,
        "fries": 3.99,
        "soda": 2.49,
        "coffee": 2.99,
        "ice cream": 4.99
    }
    
    # Display the menu to the user
    print("=== Welcome to Our Restaurant ===")
    print("Menu:")
    print("-" * 30)
    for item, price in menu.items():
        print(f"{item.title():<15} ${price:.2f}")
    print("-" * 30)
    print("Type 'done' when you finish ordering.")
    print()
    
    # Initialize variables
    order_items = []
    order_quantities = []
    total_bill = 0
    
    # Ask the user to order multiple items using a while loop
    while True:
        item = input("Enter the item you'd like to order: ").lower().strip()
        
        # Use break to stop taking orders when user types "done"
        if item == "done":
            break
        
        # Use if statements to check if item exists in menu
        if item in menu:
            try:
                quantity = int(input(f"How many {item}s would you like? "))
                if quantity <= 0:
                    print("Please enter a positive quantity.")
                    continue
                
                # Add item and quantity to order lists
                order_items.append(item)
                order_quantities.append(quantity)
                print(f"Added {quantity} {item}(s) to your order.")
            except ValueError:
                print("Please enter a valid number for quantity.")
        else:
            print(f"Sorry, '{item}' is not on our menu. Please choose from the available items.")
    
    # Calculate total bill including tax (5%)
    print("\n" + "=" * 40)
    print("YOUR ORDER SUMMARY")
    print("=" * 40)
    
    if not order_items:
        print("No items were ordered.")
        return
    
    subtotal = 0
    for i in range(len(order_items)):
        item = order_items[i]
        quantity = order_quantities[i]
        price = menu[item]
        item_total = price * quantity
        subtotal += item_total
        print(f"{item.title():<15} x{quantity:<3} ${item_total:.2f}")
    
    tax_rate = 0.05  # 5% tax
    tax_amount = subtotal * tax_rate
    total_bill = subtotal + tax_amount
    
    print("-" * 40)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax (5%): ${tax_amount:.2f}")
    print(f"Total: ${total_bill:.2f}")
    print("=" * 40)
    print("Thank you for your order!")

# Run the restaurant billing system
if __name__ == "__main__":
    restaurant_billing_system()