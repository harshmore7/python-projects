def shopping_cart_program():
    # Dictionary to store product names and prices
    products = {
        "laptop": 899.99,
        "smartphone": 699.99,
        "headphones": 149.99,
        "tablet": 449.99,
        "smartwatch": 199.99,
        "camera": 599.99,
        "keyboard": 79.99,
        "mouse": 29.99,
        "monitor": 249.99,
        "speakers": 129.99
    }
    
    # Shopping cart to store items and quantities
    cart = {}
    
    print("=== Welcome to Our Electronics Store ===")
    print("\nAvailable Products:")
    print("=" * 40)
    print(f"{'Product':<15} {'Price':<10}")
    print("-" * 40)
    
    # Display available products using a for loop
    for product, price in products.items():
        print(f"{product.title():<15} ${price:.2f}")
    
    print("=" * 40)
    print("\nType 'checkout' when you're done shopping.")
    print("Type 'cart' to view your current cart.")
    print("Type 'products' to see the product list again.")
    print("-" * 50)
    
    # Allow user to add items to shopping cart using a loop
    while True:
        item = input("\nEnter product name to add to cart: ").lower().strip()
        
        # Check if user wants to checkout
        if item == "checkout":
            break
        
        # Check if user wants to view cart
        elif item == "cart":
            display_cart(cart, products)
            continue
        
        # Check if user wants to see products again
        elif item == "products":
            print("\nAvailable Products:")
            print("-" * 30)
            for product, price in products.items():
                print(f"{product.title():<15} ${price:.2f}")
            continue
        
        # Check if item exists in store
        if item in products:
            try:
                quantity = int(input(f"How many {item}s would you like to add? "))
                
                if quantity <= 0:
                    print("Please enter a positive quantity.")
                    continue
                
                # Add item to cart or update quantity
                if item in cart:
                    cart[item] += quantity
                else:
                    cart[item] = quantity
                
                total_price = products[item] * quantity
                print(f"Added {quantity} {item}(s) to your cart. (${total_price:.2f})")
                
            except ValueError:
                print("Please enter a valid number for quantity.")
        else:
            # Show "Item not available" for items not in store
            print(f"'{item.title()}' is not available in our store.")
            print("Please choose from the available products.")
    
    # Check if cart is empty
    if not cart:
        print("\nYour cart is empty. Thank you for visiting!")
        return
    
    # Display bill summary using for loop
    display_final_bill(cart, products)

def display_cart(cart, products):
    """Display current shopping cart contents"""
    if not cart:
        print("\nYour cart is empty.")
        return
    
    print("\n" + "=" * 40)
    print("YOUR SHOPPING CART")
    print("=" * 40)
    print(f"{'Item':<15} {'Qty':<6} {'Price':<10} {'Total':<10}")
    print("-" * 40)
    
    cart_total = 0
    for item, quantity in cart.items():
        price = products[item]
        total = price * quantity
        cart_total += total
        print(f"{item.title():<15} {quantity:<6} ${price:<9.2f} ${total:.2f}")
    
    print("-" * 40)
    print(f"Cart Total: ${cart_total:.2f}")
    print("=" * 40)

def display_final_bill(cart, products):
    """Display final bill summary"""
    print("\n" + "=" * 50)
    print("FINAL BILL SUMMARY")
    print("=" * 50)
    print(f"{'Item':<15} {'Quantity':<10} {'Unit Price':<12} {'Total':<12}")
    print("-" * 50)
    
    subtotal = 0
    # Use for loop to display bill summary
    for item, quantity in cart.items():
        unit_price = products[item]
        item_total = unit_price * quantity
        subtotal += item_total
        print(f"{item.title():<15} {quantity:<10} ${unit_price:<11.2f} ${item_total:.2f}")
    
    # Calculate tax and total
    tax_rate = 0.08  # 8% tax
    tax_amount = subtotal * tax_rate
    total_amount = subtotal + tax_amount
    
    print("-" * 50)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax (8%): ${tax_amount:.2f}")
    print("=" * 50)
    print(f"TOTAL AMOUNT: ${total_amount:.2f}")
    print("=" * 50)
    print("\nThank you for shopping with us!")
    print("Your order will be processed shortly.")

# Enhanced version with remove item functionality
def enhanced_shopping_cart():
    products = {
        "laptop": 899.99,
        "smartphone": 699.99,
        "headphones": 149.99,
        "tablet": 449.99,
        "smartwatch": 199.99,
        "camera": 599.99,
        "keyboard": 79.99,
        "mouse": 29.99,
        "monitor": 249.99,
        "speakers": 129.99
    }
    
    cart = {}
    
    print("=== Welcome to Our Enhanced Electronics Store ===")
    display_products(products)
    
    while True:
        print("\nCommands: 'checkout', 'cart', 'remove', 'products', 'help'")
        action = input("\nEnter product name or command: ").lower().strip()
        
        if action == "checkout":
            break
        elif action == "cart":
            display_cart_enhanced(cart, products)
        elif action == "remove":
            remove_from_cart(cart)
        elif action == "products":
            display_products(products)
        elif action == "help":
            show_help()
        elif action in products:
            add_to_cart(action, cart, products)
        else:
            print(f"'{action.title()}' is not available. Type 'products' to see available items.")
    
    if cart:
        display_final_bill_enhanced(cart, products)
    else:
        print("\nYour cart is empty. Thank you for visiting!")

def display_products(products):
    print("\nAvailable Products:")
    print("=" * 35)
    print(f"{'Product':<15} {'Price':<10}")
    print("-" * 35)
    for product, price in products.items():
        print(f"{product.title():<15} ${price:.2f}")

def display_cart_enhanced(cart, products):
    if not cart:
        print("\nYour cart is empty.")
        return
    
    print("\n" + "=" * 45)
    print("YOUR SHOPPING CART")
    print("=" * 45)
    cart_total = 0
    for item, quantity in cart.items():
        price = products[item]
        total = price * quantity
        cart_total += total
        print(f"• {item.title():<12} x{quantity:<3} = ${total:.2f}")
    print("-" * 45)
    print(f"TOTAL: ${cart_total:.2f}")

def add_to_cart(item, cart, products):
    try:
        quantity = int(input(f"How many {item}s would you like to add? "))
        if quantity <= 0:
            print("Please enter a positive quantity.")
            return
        
        if item in cart:
            cart[item] += quantity
        else:
            cart[item] = quantity
        
        total_price = products[item] * quantity
        print(f"✓ Added {quantity} {item}(s) to cart. (${total_price:.2f})")
        
    except ValueError:
        print("Please enter a valid number.")

def remove_from_cart(cart):
    if not cart:
        print("Your cart is empty. Nothing to remove.")
        return
    
    print("\nItems in your cart:")
    for item in cart.keys():
        print(f"• {item.title()}")
    
    item_to_remove = input("Enter item name to remove: ").lower().strip()
    
    if item_to_remove in cart:
        try:
            quantity_to_remove = int(input(f"How many {item_to_remove}s to remove? (Current: {cart[item_to_remove]}): "))
            
            if quantity_to_remove <= 0:
                print("Please enter a positive quantity.")
            elif quantity_to_remove >= cart[item_to_remove]:
                del cart[item_to_remove]
                print(f"Removed all {item_to_remove}s from cart.")
            else:
                cart[item_to_remove] -= quantity_to_remove
                print(f"Removed {quantity_to_remove} {item_to_remove}(s) from cart.")
        except ValueError:
            print("Please enter a valid number.")
    else:
        print("Item not found in your cart.")

def display_final_bill_enhanced(cart, products):
    print("\n" + "✨" * 25)
    print("ORDER CONFIRMATION")
    print("✨" * 25)
    
    subtotal = 0
    for item, quantity in cart.items():
        price = products[item]
        total = price * quantity
        subtotal += total
        print(f"▸ {item.title():<12} x{quantity:<2} ${price:>7.2f} each = ${total:>7.2f}")
    
    tax_rate = 0.08
    tax_amount = subtotal * tax_rate
    grand_total = subtotal + tax_amount
    
    print("-" * 45)
    print(f"SUBTOTAL: ${subtotal:>30.2f}")
    print(f"TAX (8%): ${tax_amount:>30.2f}")
    print("=" * 45)
    print(f"GRAND TOTAL: ${grand_total:>27.2f}")
    print("=" * 45)
    print("\nThank you for your purchase! 🎉")

def show_help():
    print("\nAvailable Commands:")
    print("• Enter product name - Add item to cart")
    print("• 'cart' - View your shopping cart")
    print("• 'remove' - Remove items from cart")
    print("• 'products' - Show available products")
    print("• 'checkout' - Complete your purchase")
    print("• 'help' - Show this help message")

# Run the program
if __name__ == "__main__":
    print("Choose version:")
    print("1. Basic Shopping Cart")
    print("2. Enhanced Shopping Cart")
    choice = input("Enter your choice (1 or 2): ")
    
    if choice == "1":
        shopping_cart_program()
    else:
        enhanced_shopping_cart()