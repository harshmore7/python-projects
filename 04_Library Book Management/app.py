def library_management_system():
    # Dictionary to store books with status (Available or Issued)
    books = {
        "001": {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "status": "Available"},
        "002": {"title": "To Kill a Mockingbird", "author": "Harper Lee", "status": "Available"},
        "003": {"title": "1984", "author": "George Orwell", "status": "Issued"},
        "004": {"title": "Pride and Prejudice", "author": "Jane Austen", "status": "Available"},
        "005": {"title": "The Hobbit", "author": "J.R.R. Tolkien", "status": "Available"}
    }
    
    print("=== Welcome to Library Management System ===")
    
    # Use while loop for the menu
    while True:
        print("\n" + "=" * 40)
        print("LIBRARY MENU")
        print("=" * 40)
        print("1. Display all books")
        print("2. Issue a book")
        print("3. Return a book")
        print("4. Add new book")
        print("5. Exit")
        print("=" * 40)
        
        choice = input("Please enter your choice (1-5): ").strip()
        
        # Use if-elif-else for each operation
        # Option 1: Display all books
        if choice == "1":
            display_all_books(books)
        
        # Option 2: Issue a book
        elif choice == "2":
            issue_book(books)
        
        # Option 3: Return a book
        elif choice == "3":
            return_book(books)
        
        # Option 4: Add new book
        elif choice == "4":
            add_new_book(books)
        
        # Option 5: Exit - Use break to stop program
        elif choice == "5":
            print("\nThank you for using the Library Management System. Goodbye!")
            break
        
        # Use continue for invalid choices
        else:
            print("Invalid choice! Please enter a number between 1-5.")
            continue

def display_all_books(books):
    """Display all books in the library"""
    print("\n" + "=" * 70)
    print("LIBRARY BOOK COLLECTION")
    print("=" * 70)
    print(f"{'Book ID':<10} {'Title':<25} {'Author':<20} {'Status':<12}")
    print("-" * 70)
    
    if not books:
        print("No books available in the library.")
        return
    
    for book_id, book_info in books.items():
        status = book_info['status']
        # Color coding for status
        if status == "Available":
            status_display = "Available"
        else:
            status_display = "Issued"
        
        print(f"{book_id:<10} {book_info['title']:<25} {book_info['author']:<20} {status_display:<12}")
    
    print("=" * 70)
    print(f"Total books: {len(books)}")

def issue_book(books):
    """Issue a book to a user"""
    print("\n--- Issue a Book ---")
    
    # Display available books
    available_books = {id: info for id, info in books.items() if info['status'] == "Available"}
    
    if not available_books:
        print("No books available for issuing at the moment.")
        return
    
    print("\nAvailable Books:")
    print("-" * 50)
    for book_id, book_info in available_books.items():
        print(f"ID: {book_id} - {book_info['title']} by {book_info['author']}")
    
    book_id = input("\nEnter the Book ID you want to issue: ").strip()
    
    if book_id in books:
        if books[book_id]['status'] == "Available":
            borrower = input("Enter borrower's name: ").strip()
            if borrower:
                books[book_id]['status'] = "Issued"
                books[book_id]['borrower'] = borrower
                print(f"\n✓ Successfully issued '{books[book_id]['title']}' to {borrower}")
            else:
                print("Borrower name cannot be empty.")
        else:
            print(f"Sorry, '{books[book_id]['title']}' is already issued.")
    else:
        print("Invalid Book ID. Please check the available books list.")

def return_book(books):
    """Return a book to the library"""
    print("\n--- Return a Book ---")
    
    # Display issued books
    issued_books = {id: info for id, info in books.items() if info['status'] == "Issued"}
    
    if not issued_books:
        print("No books are currently issued.")
        return
    
    print("\nIssued Books:")
    print("-" * 60)
    for book_id, book_info in issued_books.items():
        borrower = book_info.get('borrower', 'Unknown')
        print(f"ID: {book_id} - {book_info['title']} (Borrower: {borrower})")
    
    book_id = input("\nEnter the Book ID you want to return: ").strip()
    
    if book_id in books:
        if books[book_id]['status'] == "Issued":
            books[book_id]['status'] = "Available"
            # Remove borrower information
            if 'borrower' in books[book_id]:
                del books[book_id]['borrower']
            print(f"\n✓ Successfully returned '{books[book_id]['title']}'")
        else:
            print(f"'{books[book_id]['title']}' is not issued. It's already available.")
    else:
        print("Invalid Book ID. Please check the issued books list.")

def add_new_book(books):
    """Add a new book to the library"""
    print("\n--- Add New Book ---")
    
    # Generate new book ID
    existing_ids = [int(id) for id in books.keys() if id.isdigit()]
    new_id = str(max(existing_ids) + 1 if existing_ids else 1).zfill(3)
    
    print(f"Generated Book ID: {new_id}")
    
    title = input("Enter book title: ").strip()
    if not title:
        print("Book title cannot be empty.")
        return
    
    author = input("Enter author name: ").strip()
    if not author:
        print("Author name cannot be empty.")
        return
    
    # Add the new book
    books[new_id] = {
        "title": title,
        "author": author,
        "status": "Available"
    }
    
    print(f"\n✓ Successfully added new book:")
    print(f"   ID: {new_id}")
    print(f"   Title: {title}")
    print(f"   Author: {author}")
    print(f"   Status: Available")

# Enhanced version with search functionality
def enhanced_library_management():
    books = {
        "001": {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "status": "Available", "genre": "Fiction"},
        "002": {"title": "To Kill a Mockingbird", "author": "Harper Lee", "status": "Available", "genre": "Fiction"},
        "003": {"title": "1984", "author": "George Orwell", "status": "Issued", "genre": "Science Fiction"},
        "004": {"title": "Pride and Prejudice", "author": "Jane Austen", "status": "Available", "genre": "Romance"},
        "005": {"title": "The Hobbit", "author": "J.R.R. Tolkien", "status": "Available", "genre": "Fantasy"}
    }
    
    print("=== Enhanced Library Management System ===")
    
    while True:
        print("\n" + "=" * 50)
        print("LIBRARY MENU")
        print("=" * 50)
        print("1. Display all books")
        print("2. Search for books")
        print("3. Issue a book")
        print("4. Return a book")
        print("5. Add new book")
        print("6. Remove book")
        print("7. Exit")
        print("=" * 50)
        
        choice = input("Please enter your choice (1-7): ").strip()
        
        if choice == "1":
            display_all_books_enhanced(books)
        elif choice == "2":
            search_books(books)
        elif choice == "3":
            issue_book_enhanced(books)
        elif choice == "4":
            return_book_enhanced(books)
        elif choice == "5":
            add_new_book_enhanced(books)
        elif choice == "6":
            remove_book(books)
        elif choice == "7":
            print("\nThank you for using the Enhanced Library System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1-7.")
            continue

def display_all_books_enhanced(books):
    """Enhanced display with more details"""
    print("\n" + "=" * 80)
    print("LIBRARY BOOK COLLECTION")
    print("=" * 80)
    print(f"{'Book ID':<8} {'Title':<25} {'Author':<20} {'Genre':<15} {'Status':<12}")
    print("-" * 80)
    
    if not books:
        print("No books available in the library.")
        return
    
    for book_id, book_info in books.items():
        status = "✓ Available" if book_info['status'] == "Available" else "✗ Issued"
        genre = book_info.get('genre', 'Not specified')
        print(f"{book_id:<8} {book_info['title']:<25} {book_info['author']:<20} {genre:<15} {status:<12}")
    
    print("=" * 80)

def search_books(books):
    """Search books by title, author, or genre"""
    print("\n--- Search Books ---")
    print("1. Search by Title")
    print("2. Search by Author")
    print("3. Search by Genre")
    
    search_type = input("Choose search type (1-3): ").strip()
    search_term = input("Enter search term: ").strip().lower()
    
    results = {}
    
    if search_type == "1":
        results = {id: info for id, info in books.items() if search_term in info['title'].lower()}
    elif search_type == "2":
        results = {id: info for id, info in books.items() if search_term in info['author'].lower()}
    elif search_type == "3":
        results = {id: info for id, info in books.items() if 'genre' in info and search_term in info['genre'].lower()}
    else:
        print("Invalid search type.")
        return
    
    if results:
        print(f"\nFound {len(results)} result(s):")
        print("-" * 60)
        for book_id, book_info in results.items():
            status = "Available" if book_info['status'] == "Available" else "Issued"
            print(f"ID: {book_id} - {book_info['title']} by {book_info['author']} ({status})")
    else:
        print("No books found matching your search.")

def issue_book_enhanced(books):
    """Enhanced issue book with due date"""
    print("\n--- Issue a Book ---")
    
    available_books = {id: info for id, info in books.items() if info['status'] == "Available"}
    
    if not available_books:
        print("No books available for issuing at the moment.")
        return
    
    book_id = input("Enter Book ID to issue: ").strip()
    
    if book_id in books and books[book_id]['status'] == "Available":
        borrower = input("Enter borrower's name: ").strip()
        due_date = input("Enter due date (YYYY-MM-DD): ").strip()
        
        if borrower and due_date:
            books[book_id]['status'] = "Issued"
            books[book_id]['borrower'] = borrower
            books[book_id]['due_date'] = due_date
            
            print(f"\n✓ Successfully issued:")
            print(f"   Book: {books[book_id]['title']}")
            print(f"   Borrower: {borrower}")
            print(f"   Due Date: {due_date}")
        else:
            print("Borrower name and due date are required.")
    else:
        print("Book not available for issuing.")

def return_book_enhanced(books):
    """Enhanced return book with fine calculation"""
    print("\n--- Return a Book ---")
    
    issued_books = {id: info for id, info in books.items() if info['status'] == "Issued"}
    
    if not issued_books:
        print("No books are currently issued.")
        return
    
    book_id = input("Enter Book ID to return: ").strip()
    
    if book_id in books and books[book_id]['status'] == "Issued":
        books[book_id]['status'] = "Available"
        borrower = books[book_id].get('borrower', 'Unknown')
        
        # Remove issue-related information
        for key in ['borrower', 'due_date']:
            if key in books[book_id]:
                del books[book_id][key]
        
        print(f"\n✓ Successfully returned '{books[book_id]['title']}'")
        print(f"   Thank you, {borrower}!")
    else:
        print("Book is not issued or invalid Book ID.")

def add_new_book_enhanced(books):
    """Enhanced add book with genre"""
    print("\n--- Add New Book ---")
    
    existing_ids = [int(id) for id in books.keys() if id.isdigit()]
    new_id = str(max(existing_ids) + 1 if existing_ids else 1).zfill(3)
    
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    genre = input("Enter genre: ").strip()
    
    if not title or not author:
        print("Title and author are required.")
        return
    
    books[new_id] = {
        "title": title,
        "author": author,
        "genre": genre,
        "status": "Available"
    }
    
    print(f"\n✓ Successfully added:")
    print(f"   ID: {new_id} | {title} by {author} ({genre})")

def remove_book(books):
    """Remove a book from the library"""
    print("\n--- Remove Book ---")
    
    book_id = input("Enter Book ID to remove: ").strip()
    
    if book_id in books:
        book_title = books[book_id]['title']
        if books[book_id]['status'] == "Issued":
            print(f"Cannot remove '{book_title}' as it is currently issued.")
        else:
            del books[book_id]
            print(f"✓ Successfully removed '{book_title}' from the library.")
    else:
        print("Invalid Book ID.")

# Run the program
if __name__ == "__main__":
    print("Choose Library System Version:")
    print("1. Basic Library Management")
    print("2. Enhanced Library Management")
    version_choice = input("Enter your choice (1 or 2): ").strip()
    
    if version_choice == "1":
        library_management_system()
    else:
        enhanced_library_management()