from library import Library
from datetime import datetime, timedelta


def main():
    # Initialize library
    library = Library.get_instance()
    
    # Add books
    print("=== Adding Books ===")
    book1 = library.add_book("1984", "George Orwell", "978-0451524935", "Fiction")
    book2 = library.add_book("Clean Code", "Robert Martin", "978-0132350884", "Technology")
    print(f"Added: {book1.title} by {book1.author}")
    print(f"Added: {book2.title} by {book2.author}")
    
    # Add book copies
    library.add_book_item(book1.isbn, "COPY001")
    library.add_book_item(book1.isbn, "COPY002")
    library.add_book_item(book2.isbn, "COPY003")
    print("Added 3 book copies")
    
    # Register members
    print("\n=== Registering Members ===")
    member1 = library.register_member("M001", "John Doe", "john@email.com")
    member2 = library.register_member("M002", "Jane Smith", "jane@email.com")
    print(f"Registered: {member1.name}")
    print(f"Registered: {member2.name}")
    
    # Checkout books
    print("\n=== Checkout Books ===")
    print(library.checkout_book("M001", "COPY001"))
    print(library.checkout_book("M001", "COPY003"))
    print(library.checkout_book("M002", "COPY002"))
    
    # Search books
    print("\n=== Search Books ===")
    results = library.search_books("1984")
    for book in results:
        print(f"Found: {book.title} - Available copies: {library.get_available_copies(book.isbn)}")
    
    # View member info
    print("\n=== Member Info ===")
    print(f"{member1.name} has {len(member1.borrowed_items)} books borrowed")
    
    # Return book
    print("\n=== Return Book ===")
    print(library.return_book("COPY001"))
    print(f"{member1.name} now has {len(member1.borrowed_items)} books borrowed")
    
    # Try to checkout more than limit
    print("\n=== Testing Limits ===")
    for i in range(4, 8):
        isbn = f"978-000000000{i}"
        library.add_book(f"Book {i}", "Author", isbn, "General")
        library.add_book_item(isbn, f"COPY00{i}")
        result = library.checkout_book("M002", f"COPY00{i}")
        print(result)


if __name__ == "__main__":
    main()
