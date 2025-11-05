from typing import Dict, List, Optional
from book import Book, BookItem


class Catalog:
    def __init__(self):
        self.books: Dict[str, Book] = {}
        self.book_items: Dict[str, BookItem] = {}

    def add_book(self, book: Book) -> bool:
        if book.isbn in self.books:
            return False
        self.books[book.isbn] = book
        return True

    def add_book_item(self, item: BookItem) -> bool:
        if item.barcode in self.book_items:
            return False
        self.book_items[item.barcode] = item
        return True

    def search_by_title(self, title: str) -> List[Book]:
        return [book for book in self.books.values() 
                if title.lower() in book.title.lower()]

    def search_by_author(self, author: str) -> List[Book]:
        return [book for book in self.books.values() 
                if author.lower() in book.author.lower()]

    def search_by_isbn(self, isbn: str) -> Optional[Book]:
        return self.books.get(isbn)

    def get_book_item(self, barcode: str) -> Optional[BookItem]:
        return self.book_items.get(barcode)

    def get_available_items(self, isbn: str) -> List[BookItem]:
        return [item for item in self.book_items.values() 
                if item.book.isbn == isbn and item.is_available()]
