from typing import Dict, Optional
from account import Account, CheckingAccount, SavingsAccount


class Bank:
    def __init__(self):
        self.accounts: Dict[str, Account] = {}

    def create_account(self, account_number: str, pin: str, account_type: str, initial_balance: float = 0.0) -> Optional[Account]:
        if account_number in self.accounts:
            return None
        
        if account_type.lower() == "checking":
            account = CheckingAccount(account_number, pin, initial_balance)
        elif account_type.lower() == "savings":
            account = SavingsAccount(account_number, pin, initial_balance)
        else:
            return None
        
        self.accounts[account_number] = account
        return account

    def get_account(self, account_number: str) -> Optional[Account]:
        return self.accounts.get(account_number)

    def authenticate(self, account_number: str, pin: str) -> Optional[Account]:
        account = self.get_account(account_number)
        if account and account.verify_pin(pin):
            return account
        return None
