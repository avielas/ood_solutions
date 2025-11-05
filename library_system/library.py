from typing import Optional, List
from book import Book, BookItem
from user import Member, Librarian
from catalog import Catalog
from transaction import Transaction
from datetime import datetime, timedelta


class Library:
    _instance = None

    @staticmethod
    def get_instance():
        if Library._instance is None:
            Library._instance = Library()
        return Library._instance

    def __init__(self):
        if Library._instance is not None:
            raise Exception("Use get_instance()")
        self.catalog = Catalog()
        self.members = {}
        self.librarians = {}
        self.transactions: List[Transaction] = []

    def add_book(self, title: str, author: str, isbn: str, category: str) -> Optional[Book]:
        book = Book(isbn, title, author, category)
        if self.catalog.add_book(book):
            return book
        return None

    def add_book_item(self, isbn: str, barcode: str) -> Optional[BookItem]:
        book = self.catalog.search_by_isbn(isbn)
        if not book:
            return None
        item = BookItem(barcode, book)
        self.catalog.add_book_item(item)
        return item

    def register_member(self, member_id: str, name: str, email: str) -> Optional[Member]:
        if member_id in self.members:
            return None
        member = Member(member_id, name, email)
        self.members[member_id] = member
        return member

    def add_librarian(self, librarian_id: str, name: str, email: str) -> Optional[Librarian]:
        if librarian_id in self.librarians:
            return None
        librarian = Librarian(librarian_id, name, email)
        self.librarians[librarian_id] = librarian
        return librarian

    def checkout_book(self, member_id: str, barcode: str) -> str:
        member = self.members.get(member_id)
        if not member:
            return "Member not found."
        
        if not member.can_borrow():
            return "Member has reached borrowing limit or has unpaid fines."
        
        item = self.catalog.get_book_item(barcode)
        if not item:
            return "Book item not found."
        
        if not item.is_available():
            return "Book is not available."
        
        due_date = datetime.now() + timedelta(days=14)
        if item.checkout(member, due_date):
            member.borrow_book(item)
            transaction = Transaction(item, member, "CHECKOUT", due_date)
            self.transactions.append(transaction)
            return f"Book checked out successfully. Due date: {due_date.strftime('%Y-%m-%d')}"
        
        return "Checkout failed."

    def return_book(self, barcode: str) -> str:
        item = self.catalog.get_book_item(barcode)
        if not item:
            return "Book item not found."
        
        if item.is_available():
            return "Book is not currently borrowed."
        
        member = item.borrowed_by
        days_overdue = (datetime.now() - item.due_date).days
        
        if item.return_item():
            member.return_book(item)
            transaction = Transaction(item, member, "RETURN")
            self.transactions.append(transaction)
            
            if days_overdue > 0:
                fine_amount = days_overdue * 0.50  # $0.50 per day
                member.add_fine(fine_amount, f"Overdue by {days_overdue} days")
                return f"Book returned. Fine: ${fine_amount:.2f} for {days_overdue} days overdue."
            
            return "Book returned successfully."
        
        return "Return failed."

    def search_books(self, query: str) -> List[Book]:
        results = self.catalog.search_by_title(query)
        results.extend(self.catalog.search_by_author(query))
        return list(set(results))  # Remove duplicates

    def get_available_copies(self, isbn: str) -> int:
        items = self.catalog.get_available_items(isbn)
        return len(items)
