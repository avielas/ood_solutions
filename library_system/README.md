# Library Management System Design

## Problem Statement

Design a library management system that can:
- Manage books, members, and librarians
- Handle book borrowing and returning
- Track due dates and fines
- Search books by various criteria
- Manage multiple copies of books
- Reserve books
- Generate reports

## Requirements

1. **Book Management**
   - Add/remove books
   - Multiple copies of same book
   - Track availability
   - Book categories and authors

2. **Member Management**
   - Register members
   - Track borrowed books
   - Calculate fines for overdue books
   - Borrowing limits

3. **Borrowing System**
   - Check out books
   - Return books
   - Renew books
   - Reserve books
   - Due date tracking

4. **Search & Catalog**
   - Search by title, author, ISBN
   - Browse by category
   - Check availability
   - View book details

## Design Approach

### Key Classes

1. **Library** - Main system controller
2. **Book** - Represents book information
3. **BookItem** - Individual copy of a book
4. **Member** - Library member with borrowing privileges
5. **Librarian** - Staff with administrative privileges
6. **Transaction** - Records borrow/return operations
7. **Fine** - Tracks overdue fines
8. **Catalog** - Search and indexing system

### Design Patterns Used

- **Singleton Pattern** - Single library instance
- **Factory Pattern** - Creating different user types
- **Observer Pattern** - Notification for due dates
- **Strategy Pattern** - Different search strategies

## Class Diagram

```
Library
├── Catalog
│   └── Book[]
│       └── BookItem[]
├── User[]
│   ├── Member
│   └── Librarian
├── Transaction[]
└── Fine[]
```

## Usage Example

```python
# Initialize library
library = Library.get_instance()

# Add books
book = library.add_book("1984", "George Orwell", "978-0451524935", "Fiction")
library.add_book_item(book.isbn, "COPY001")

# Register member
member = library.register_member("M001", "John Doe")

# Borrow book
library.checkout_book("M001", "COPY001")

# Return book
library.return_book("COPY001")
```

## Key Features

- ✅ Book catalog management
- ✅ Member registration
- ✅ Borrow/return operations
- ✅ Due date tracking
- ✅ Fine calculation
- ✅ Book reservation
- ✅ Search functionality
- ✅ Multiple copies support
