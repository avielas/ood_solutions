from abc import ABC, abstractmethod
from datetime import datetime
from typing import List


class Transaction:
    def __init__(self, transaction_type: str, amount: float, balance: float):
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance = balance
        self.timestamp = datetime.now()

    def __str__(self):
        return f"{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')} - {self.transaction_type}: ${self.amount:.2f} (Balance: ${self.balance:.2f})"


class Account(ABC):
    def __init__(self, account_number: str, pin: str, initial_balance: float = 0.0):
        self.account_number = account_number
        self._pin = pin
        self._balance = initial_balance
        self.transactions: List[Transaction] = []
        self.failed_attempts = 0
        self.is_locked = False

    def verify_pin(self, pin: str) -> bool:
        if self.is_locked:
            return False
        if self._pin == pin:
            self.failed_attempts = 0
            return True
        self.failed_attempts += 1
        if self.failed_attempts >= 3:
            self.is_locked = True
        return False

    def get_balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self._balance += amount
        self.transactions.append(Transaction("DEPOSIT", amount, self._balance))
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self._balance:
            return False
        if not self._can_withdraw(amount):
            return False
        self._balance -= amount
        self.transactions.append(Transaction("WITHDRAWAL", amount, self._balance))
        return True

    def transfer(self, amount: float, to_account: 'Account') -> bool:
        if amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        to_account._balance += amount
        self.transactions.append(Transaction("TRANSFER_OUT", amount, self._balance))
        to_account.transactions.append(Transaction("TRANSFER_IN", amount, to_account._balance))
        return True

    @abstractmethod
    def _can_withdraw(self, amount: float) -> bool:
        pass

    def get_transaction_history(self) -> List[Transaction]:
        return self.transactions[-10:]  # Last 10 transactions


class CheckingAccount(Account):
    def __init__(self, account_number: str, pin: str, initial_balance: float = 0.0):
        super().__init__(account_number, pin, initial_balance)
        self.daily_withdrawal_limit = 1000.0
        self.daily_withdrawn = 0.0

    def _can_withdraw(self, amount: float) -> bool:
        return self.daily_withdrawn + amount <= self.daily_withdrawal_limit

    def reset_daily_limit(self):
        self.daily_withdrawn = 0.0


class SavingsAccount(Account):
    def __init__(self, account_number: str, pin: str, initial_balance: float = 0.0):
        super().__init__(account_number, pin, initial_balance)
        self.withdrawal_limit = 6  # Monthly withdrawal limit
        self.withdrawals_this_month = 0

    def _can_withdraw(self, amount: float) -> bool:
        return self.withdrawals_this_month < self.withdrawal_limit

    def reset_monthly_limit(self):
        self.withdrawals_this_month = 0
