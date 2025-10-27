def movie_ticket_booking():
    # Store movies and their ticket prices in a dictionary
    movies = {
        "avatar": {"title": "Avatar: The Way of Water", "price": 15.50, "genre": "Sci-Fi"},
        "avengers": {"title": "Avengers: Endgame", "price": 14.00, "genre": "Action"},
        "inception": {"title": "Inception", "price": 12.50, "genre": "Thriller"},
        "titanic": {"title": "Titanic", "price": 11.00, "genre": "Romance"},
        "joker": {"title": "Joker", "price": 13.50, "genre": "Drama"},
        "matrix": {"title": "The Matrix", "price": 10.00, "genre": "Sci-Fi"},
        "frozen": {"title": "Frozen II", "price": 9.50, "genre": "Animation"}
    }
    
    # Dictionary to track booking history
    booking_history = []
    
    print("🎬 Welcome to Movie Ticket Booking System! 🎬")
    print("=" * 55)
    
    # Use while loop to keep booking multiple users until "exit"
    while True:
        print("\n" + "=" * 55)
        print("MOVIE BOOKING MENU")
        print("=" * 55)
        print("1. View Available Movies")
        print("2. Book Tickets")
        print("3. View Booking History")
        print("4. Exit")
        print("=" * 55)
        
        choice = input("Please select an option (1-4): ").strip()
        
        if choice == "1":
            display_movies(movies)
        
        elif choice == "2":
            book_tickets(movies, booking_history)
        
        elif choice == "3":
            view_booking_history(booking_history)
        
        elif choice == "4":
            print("\nThank you for using our Movie Ticket Booking System! 🎭")
            break
        
        else:
            print("Invalid option! Please choose between 1-4.")
            continue

def display_movies(movies):
    """Display all available movies using a for loop"""
    print("\n" + "=" * 60)
    print("AVAILABLE MOVIES")
    print("=" * 60)
    print(f"{'Movie':<25} {'Genre':<12} {'Price':<10}")
    print("-" * 60)
    
    for movie_key, movie_info in movies.items():
        print(f"{movie_info['title']:<25} {movie_info['genre']:<12} ${movie_info['price']:<9.2f}")
    
    print("=" * 60)
    print(f"Total movies available: {len(movies)}")

def book_tickets(movies, booking_history):
    """Handle ticket booking process"""
    print("\n--- Book Tickets ---")
    print("Type 'exit' at any time to return to main menu")
    print("Available movies:")
    print("-" * 40)
    
    # Display movie list for booking
    for i, (movie_key, movie_info) in enumerate(movies.items(), 1):
        print(f"{i}. {movie_info['title']} - ${movie_info['price']}")
    
    while True:
        movie_choice = input("\nEnter movie name or number: ").strip().lower()
        
        # Use break when user types "exit"
        if movie_choice == "exit":
            print("Returning to main menu...")
            break
        
        selected_movie = None
        
        # Handle numeric selection
        if movie_choice.isdigit():
            movie_index = int(movie_choice) - 1
            movie_keys = list(movies.keys())
            if 0 <= movie_index < len(movie_keys):
                selected_movie = movie_keys[movie_index]
            else:
                print("Invalid movie number. Please try again.")
                continue
        
        # Handle text selection
        else:
            # Find movie by partial name match
            matching_movies = []
            for movie_key, movie_info in movies.items():
                if movie_choice in movie_key.lower() or movie_choice in movie_info['title'].lower():
                    matching_movies.append((movie_key, movie_info))
            
            if len(matching_movies) == 1:
                selected_movie = matching_movies[0][0]
            elif len(matching_movies) > 1:
                print("Multiple movies found. Please be more specific:")
                for movie_key, movie_info in matching_movies:
                    print(f"  - {movie_info['title']}")
                continue
            else:
                # If movie not in list → show "Not available"
                print("❌ Movie not available. Please choose from the list.")
                # Use continue when user inputs invalid movie name
                continue
        
        # Ask for number of tickets
        while True:
            try:
                num_tickets = input(f"How many tickets for '{movies[selected_movie]['title']}'? ").strip()
                
                if num_tickets.lower() == "exit":
                    break
                
                num_tickets = int(num_tickets)
                
                if num_tickets <= 0:
                    print("Please enter a positive number of tickets.")
                    continue
                
                # Calculate total cost
                price_per_ticket = movies[selected_movie]['price']
                total_cost = price_per_ticket * num_tickets
                
                # Apply conditions: If user books more than 5 tickets → give 10% discount
                discount = 0
                if num_tickets > 5:
                    discount = total_cost * 0.10
                    total_cost -= discount
                    print(f"🎉 You got a 10% discount for booking more than 5 tickets!")
                    print(f"Discount amount: ${discount:.2f}")
                
                # Display booking summary
                print("\n" + "=" * 50)
                print("BOOKING SUMMARY")
                print("=" * 50)
                print(f"Movie: {movies[selected_movie]['title']}")
                print(f"Genre: {movies[selected_movie]['genre']}")
                print(f"Number of tickets: {num_tickets}")
                print(f"Price per ticket: ${price_per_ticket:.2f}")
                if discount > 0:
                    print(f"Discount (10%): -${discount:.2f}")
                print(f"Total cost: ${total_cost:.2f}")
                print("=" * 50)
                
                # Confirm booking
                confirm = input("\nConfirm booking? (yes/no): ").strip().lower()
                if confirm in ['yes', 'y']:
                    # Save booking to history
                    booking_info = {
                        'movie': movies[selected_movie]['title'],
                        'tickets': num_tickets,
                        'total': total_cost,
                        'discount': discount
                    }
                    booking_history.append(booking_info)
                    
                    print("✅ Booking confirmed! Enjoy your movie! 🍿")
                    print(f"🎫 Tickets booked: {num_tickets}")
                    print(f"💵 Total paid: ${total_cost:.2f}")
                else:
                    print("Booking cancelled.")
                
                break
                
            except ValueError:
                print("Please enter a valid number for tickets.")
                continue
        
        break

def view_booking_history(booking_history):
    """Display booking history"""
    print("\n" + "=" * 60)
    print("BOOKING HISTORY")
    print("=" * 60)
    
    if not booking_history:
        print("No bookings yet.")
        return
    
    total_spent = 0
    total_tickets = 0
    total_discount = 0
    
    for i, booking in enumerate(booking_history, 1):
        print(f"\nBooking #{i}:")
        print(f"  Movie: {booking['movie']}")
        print(f"  Tickets: {booking['tickets']}")
        print(f"  Total: ${booking['total']:.2f}")
        if booking['discount'] > 0:
            print(f"  Discount saved: ${booking['discount']:.2f}")
        
        total_spent += booking['total']
        total_tickets += booking['tickets']
        total_discount += booking['discount']
    
    print("\n" + "-" * 60)
    print(f"SUMMARY:")
    print(f"Total bookings: {len(booking_history)}")
    print(f"Total tickets: {total_tickets}")
    print(f"Total spent: ${total_spent:.2f}")
    print(f"Total discount saved: ${total_discount:.2f}")
    print("=" * 60)

# Enhanced version with additional features
def enhanced_movie_booking():
    movies = {
        "avatar": {"title": "Avatar: The Way of Water", "price": 15.50, "genre": "Sci-Fi", "rating": "PG-13"},
        "avengers": {"title": "Avengers: Endgame", "price": 14.00, "genre": "Action", "rating": "PG-13"},
        "inception": {"title": "Inception", "price": 12.50, "genre": "Thriller", "rating": "PG-13"},
        "titanic": {"title": "Titanic", "price": 11.00, "genre": "Romance", "rating": "PG-13"},
        "joker": {"title": "Joker", "price": 13.50, "genre": "Drama", "rating": "R"},
        "matrix": {"title": "The Matrix", "price": 10.00, "genre": "Sci-Fi", "rating": "R"},
        "frozen": {"title": "Frozen II", "price": 9.50, "genre": "Animation", "rating": "PG"}
    }
    
    print("🎬 ENHANCED MOVIE TICKET BOOKING SYSTEM 🎬")
    print("=" * 65)
    
    booking_history = []
    
    while True:
        print("\nOptions: 'book', 'movies', 'history', 'exit'")
        command = input("What would you like to do? ").strip().lower()
        
        # Use break when user types "exit"
        if command == "exit":
            print("\nThank you for using our Enhanced Movie Booking System! 🎭")
            break
        
        elif command == "movies":
            display_enhanced_movies(movies)
        
        elif command == "book":
            enhanced_book_tickets(movies, booking_history)
        
        elif command == "history":
            view_booking_history(booking_history)
        
        else:
            print("Invalid command. Please use: book, movies, history, or exit")
            continue

def display_enhanced_movies(movies):
    """Enhanced movie display with more details"""
    print("\n" + "=" * 70)
    print("AVAILABLE MOVIES")
    print("=" * 70)
    print(f"{'Movie':<25} {'Genre':<12} {'Rating':<8} {'Price':<10}")
    print("-" * 70)
    
    for movie_info in movies.values():
        print(f"{movie_info['title']:<25} {movie_info['genre']:<12} {movie_info['rating']:<8} ${movie_info['price']:<9.2f}")
    
    print("=" * 70)

def enhanced_book_tickets(movies, booking_history):
    """Enhanced booking with seat selection and timing"""
    print("\n--- Enhanced Ticket Booking ---")
    
    # Display movies
    for i, (movie_key, movie_info) in enumerate(movies.items(), 1):
        print(f"{i}. {movie_info['title']} ({movie_info['rating']}) - ${movie_info['price']}")
    
    while True:
        movie_input = input("\nEnter movie name/number (or 'back' to return): ").strip().lower()
        
        if movie_input == "back":
            return
        
        if movie_input == "exit":
            print("Returning to main menu...")
            break
        
        selected_movie = None
        
        # Handle movie selection
        if movie_input.isdigit():
            movie_index = int(movie_input) - 1
            movie_keys = list(movies.keys())
            if 0 <= movie_index < len(movie_keys):
                selected_movie = movie_keys[movie_index]
            else:
                print("Invalid movie number.")
                continue
        else:
            # Find movie by name
            for movie_key, movie_info in movies.items():
                if movie_input in movie_key.lower() or movie_input in movie_info['title'].lower():
                    selected_movie = movie_key
                    break
            
            if not selected_movie:
                # If movie not in list → show "Not available"
                print("❌ Movie not available. Please choose from the list.")
                # Use continue when user inputs invalid movie name
                continue
        
        # Show movie details
        movie = movies[selected_movie]
        print(f"\nSelected: {movie['title']}")
        print(f"Genre: {movie['genre']} | Rating: {movie['rating']} | Price: ${movie['price']}")
        
        # Get number of tickets
        while True:
            try:
                tickets_input = input("\nNumber of tickets (or 'back'): ").strip()
                
                if tickets_input == "back":
                    break
                if tickets_input == "exit":
                    return
                
                num_tickets = int(tickets_input)
                
                if num_tickets <= 0:
                    print("Please enter a positive number.")
                    continue
                if num_tickets > 20:
                    print("Maximum 20 tickets per booking.")
                    continue
                
                break
                
            except ValueError:
                print("Please enter a valid number.")
                continue
        
        if tickets_input == "back":
            continue
        
        # Calculate cost with conditions
        base_cost = movie['price'] * num_tickets
        discount = 0
        
        # Apply conditions: If user books more than 5 tickets → give 10% discount
        if num_tickets > 5:
            discount = base_cost * 0.10
        
        total_cost = base_cost - discount
        
        # Show timing options
        print("\nAvailable showtimes:")
        showtimes = ["2:00 PM", "5:30 PM", "8:00 PM", "10:30 PM"]
        for i, time in enumerate(showtimes, 1):
            print(f"{i}. {time}")
        
        while True:
            time_choice = input("Select showtime (1-4): ").strip()
            if time_choice in ['1', '2', '3', '4']:
                selected_time = showtimes[int(time_choice) - 1]
                break
            else:
                print("Please select a valid showtime (1-4).")
                continue
        
        # Final confirmation
        print("\n" + "=" * 50)
        print("BOOKING CONFIRMATION")
        print("=" * 50)
        print(f"Movie: {movie['title']}")
        print(f"Showtime: {selected_time}")
        print(f"Tickets: {num_tickets}")
        print(f"Price per ticket: ${movie['price']:.2f}")
        if discount > 0:
            print(f"Discount (10%): -${discount:.2f}")
        print(f"Total: ${total_cost:.2f}")
        print("=" * 50)
        
        confirm = input("\nConfirm booking? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            # Save booking
            booking_info = {
                'movie': movie['title'],
                'showtime': selected_time,
                'tickets': num_tickets,
                'total': total_cost,
                'discount': discount
            }
            booking_history.append(booking_info)
            
            print("\n✅ Booking confirmed! 🎉")
            print(f"🎬 {movie['title']}")
            print(f"🕒 {selected_time}")
            print(f"🎫 {num_tickets} tickets")
            print(f"💵 Total: ${total_cost:.2f}")
            print("\nEnjoy your movie! 🍿")
        else:
            print("Booking cancelled.")
        
        break

# Run the system
if __name__ == "__main__":
    print("🎟️ MOVIE TICKET BOOKING SYSTEMS 🎟️")
    print("=" * 45)
    print("Choose version:")
    print("1. Basic Booking System")
    print("2. Enhanced Booking System")
    
    choice = input("Enter your choice (1 or 2): ").strip()
    
    if choice == "1":
        movie_ticket_booking()
    else:
        enhanced_movie_booking()