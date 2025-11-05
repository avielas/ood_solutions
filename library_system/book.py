from enum import Enum
from datetime import datetime
from typing import Optional


class BookStatus(Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"
    RESERVED = "reserved"
    LOST = "lost"


class Book:
    def __init__(self, isbn: str, title: str, author: str, category: str):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.category = category
        self.publication_date = None

    def get_details(self) -> str:
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"


class BookItem:
    def __init__(self, barcode: str, book: Book):
        self.barcode = barcode
        self.book = book
        self.status = BookStatus.AVAILABLE
        self.borrowed_by = None
        self.due_date: Optional[datetime] = None

    def is_available(self) -> bool:
        return self.status == BookStatus.AVAILABLE

    def checkout(self, member, due_date: datetime) -> bool:
        if not self.is_available():
            return False
        self.status = BookStatus.BORROWED
        self.borrowed_by = member
        self.due_date = due_date
        return True

    def return_item(self) -> bool:
        if self.status != BookStatus.BORROWED:
            return False
        self.status = BookStatus.AVAILABLE
        self.borrowed_by = None
        self.due_date = None
        return True

    def reserve(self, member) -> bool:
        if self.status != BookStatus.AVAILABLE:
            return False
        self.status = BookStatus.RESERVED
        self.borrowed_by = member
        return True
