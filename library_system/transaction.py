from datetime import datetime
from typing import Optional


class Transaction:
    _counter = 0

    def __init__(self, book_item, member, transaction_type: str, due_date: Optional[datetime] = None):
        Transaction._counter += 1
        self.transaction_id = f"TXN{Transaction._counter:06d}"
        self.book_item = book_item
        self.member = member
        self.transaction_type = transaction_type  # CHECKOUT, RETURN, RESERVE
        self.transaction_date = datetime.now()
        self.due_date = due_date

    def __str__(self):
        return f"{self.transaction_id}: {self.transaction_type} - {self.book_item.book.title} by {self.member.name}"
