from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        pass


class CashPayment(Payment):
    def __init__(self):
        self.inserted_amount = 0.0
    
    def insert_cash(self, amount: float):
        self.inserted_amount += amount
    
    def process_payment(self, amount: float) -> bool:
        return self.inserted_amount >= amount
    
    def get_change(self, amount: float) -> float:
        change = self.inserted_amount - amount
        self.inserted_amount = 0.0
        return max(0, change)
    
    def return_cash(self) -> float:
        cash = self.inserted_amount
        self.inserted_amount = 0.0
        return cash


class CardPayment(Payment):
    def __init__(self, card_number: str):
        self.card_number = card_number
    
    def process_payment(self, amount: float) -> bool:
        # Simulate card processing
        return len(self.card_number) >= 16
