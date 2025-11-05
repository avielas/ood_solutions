from abc import ABC
from typing import List


class Fine:
    def __init__(self, amount: float, reason: str):
        self.amount = amount
        self.reason = reason
        self.is_paid = False

    def pay(self) -> bool:
        self.is_paid = True
        return True


class User(ABC):
    def __init__(self, user_id: str, name: str, email: str):
        self.user_id = user_id
        self.name = name
        self.email = email

    def get_info(self) -> str:
        return f"{self.name} ({self.user_id})"


class Member(User):
    def __init__(self, user_id: str, name: str, email: str):
        super().__init__(user_id, name, email)
        self.borrowed_items = []
        self.fines: List[Fine] = []
        self.max_books = 5

    def can_borrow(self) -> bool:
        if len(self.borrowed_items) >= self.max_books:
            return False
        if self.get_total_fines() > 0:
            return False
        return True

    def get_total_fines(self) -> float:
        return sum(fine.amount for fine in self.fines if not fine.is_paid)

    def borrow_book(self, item) -> bool:
        if not self.can_borrow():
            return False
        self.borrowed_items.append(item)
        return True

    def return_book(self, item) -> bool:
        if item in self.borrowed_items:
            self.borrowed_items.remove(item)
            return True
        return False

    def add_fine(self, amount: float, reason: str):
        fine = Fine(amount, reason)
        self.fines.append(fine)


class Librarian(User):
    def __init__(self, user_id: str, name: str, email: str):
        super().__init__(user_id, name, email)
        self.employee_id = user_id
