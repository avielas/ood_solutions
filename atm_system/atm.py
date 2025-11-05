from abc import ABC, abstractmethod
from typing import Optional
from account import Account
from bank import Bank
from cash_dispenser import CashDispenser


class ATMState(ABC):
    @abstractmethod
    def insert_card(self, atm: 'ATM', card_number: str) -> str:
        pass

    @abstractmethod
    def enter_pin(self, atm: 'ATM', pin: str) -> str:
        pass

    @abstractmethod
    def execute_transaction(self, atm: 'ATM', transaction_type: str, amount: float = 0, to_account: str = None) -> str:
        pass

    @abstractmethod
    def eject_card(self, atm: 'ATM') -> str:
        pass


class IdleState(ATMState):
    def insert_card(self, atm: 'ATM', card_number: str) -> str:
        atm.current_card = card_number
        atm.set_state(atm.card_inserted_state)
        return "Card inserted. Please enter PIN."

    def enter_pin(self, atm: 'ATM', pin: str) -> str:
        return "Please insert card first."

    def execute_transaction(self, atm: 'ATM', transaction_type: str, amount: float = 0, to_account: str = None) -> str:
        return "Please insert card first."

    def eject_card(self, atm: 'ATM') -> str:
        return "No card inserted."


class CardInsertedState(ATMState):
    def insert_card(self, atm: 'ATM', card_number: str) -> str:
        return "Card already inserted."

    def enter_pin(self, atm: 'ATM', pin: str) -> str:
        account = atm.bank.authenticate(atm.current_card, pin)
        if account:
            atm.current_account = account
            atm.set_state(atm.authenticated_state)
            return "Authentication successful."
        return "Invalid PIN. Card ejected." if atm._eject_card() else "Error"

    def execute_transaction(self, atm: 'ATM', transaction_type: str, amount: float = 0, to_account: str = None) -> str:
        return "Please enter PIN first."

    def eject_card(self, atm: 'ATM') -> str:
        atm._eject_card()
        return "Card ejected."


class AuthenticatedState(ATMState):
    def insert_card(self, atm: 'ATM', card_number: str) -> str:
        return "Session in progress."

    def enter_pin(self, atm: 'ATM', pin: str) -> str:
        return "Already authenticated."

    def execute_transaction(self, atm: 'ATM', transaction_type: str, amount: float = 0, to_account: str = None) -> str:
        if transaction_type == "balance":
            return f"Balance: ${atm.current_account.get_balance():.2f}"
        elif transaction_type == "withdraw":
            if not atm.cash_dispenser.has_cash(amount):
                return "ATM has insufficient cash."
            if atm.current_account.withdraw(amount):
                dispensed = atm.cash_dispenser.dispense_cash(amount)
                return f"Withdrawn ${amount:.2f}. Please collect cash."
            return "Insufficient funds or withdrawal limit exceeded."
        elif transaction_type == "deposit":
            if atm.current_account.deposit(amount):
                return f"Deposited ${amount:.2f}."
            return "Invalid deposit amount."
        elif transaction_type == "transfer":
            to_acc = atm.bank.get_account(to_account)
            if not to_acc:
                return "Invalid destination account."
            if atm.current_account.transfer(amount, to_acc):
                return f"Transferred ${amount:.2f} to {to_account}."
            return "Transfer failed."
        return "Invalid transaction type."

    def eject_card(self, atm: 'ATM') -> str:
        atm._eject_card()
        return "Transaction complete. Card ejected."


class ATM:
    _instance = None

    @staticmethod
    def get_instance():
        if ATM._instance is None:
            ATM._instance = ATM()
        return ATM._instance

    def __init__(self):
        if ATM._instance is not None:
            raise Exception("Use get_instance()")
        self.bank = Bank()
        self.cash_dispenser = CashDispenser()
        self.idle_state = IdleState()
        self.card_inserted_state = CardInsertedState()
        self.authenticated_state = AuthenticatedState()
        self.current_state = self.idle_state
        self.current_card: Optional[str] = None
        self.current_account: Optional[Account] = None

    def set_state(self, state: ATMState):
        self.current_state = state

    def insert_card(self, card_number: str) -> str:
        return self.current_state.insert_card(self, card_number)

    def enter_pin(self, pin: str) -> str:
        return self.current_state.enter_pin(self, pin)

    def check_balance(self) -> str:
        return self.current_state.execute_transaction(self, "balance")

    def withdraw(self, amount: float) -> str:
        return self.current_state.execute_transaction(self, "withdraw", amount)

    def deposit(self, amount: float) -> str:
        return self.current_state.execute_transaction(self, "deposit", amount)

    def transfer(self, amount: float, to_account: str) -> str:
        return self.current_state.execute_transaction(self, "transfer", amount, to_account)

    def eject_card(self) -> str:
        return self.current_state.eject_card(self)

    def _eject_card(self) -> bool:
        self.current_card = None
        self.current_account = None
        self.set_state(self.idle_state)
        return True
