# ATM System Design

## Problem Statement

Design an ATM (Automated Teller Machine) that can:
- Authenticate users with card and PIN
- Check account balance
- Withdraw cash
- Deposit cash
- Transfer money between accounts
- Print transaction receipts
- Handle multiple account types

## Requirements

1. **User Authentication**
   - Card validation
   - PIN verification
   - Account lockout after failed attempts
   - Session management

2. **Account Management**
   - Multiple account types (Checking, Savings)
   - Balance inquiry
   - Transaction history
   - Account linking

3. **Transaction Operations**
   - Cash withdrawal with denomination selection
   - Cash deposit
   - Fund transfer
   - Daily withdrawal limits
   - Insufficient funds handling

4. **ATM Management**
   - Cash inventory tracking
   - Denomination management
   - Out-of-service state
   - Transaction logging

## Design Approach

### Key Classes

1. **ATM** - Main controller managing operations and cash inventory
2. **Card** - Represents ATM card with card number
3. **Account** - Abstract account with balance and transactions
4. **CheckingAccount** / **SavingsAccount** - Concrete account types
5. **Bank** - Manages accounts and validates transactions
6. **Transaction** - Records operation details
7. **CashDispenser** - Manages cash denominations
8. **State** - ATM operational states

### Design Patterns Used

- **State Pattern** - ATM operational states
- **Strategy Pattern** - Different transaction types
- **Singleton Pattern** - Single ATM instance
- **Factory Pattern** - Account creation

## Class Diagram

```
ATM
├── CashDispenser
├── CardReader
├── Bank
│   └── Account[]
│       ├── CheckingAccount
│       └── SavingsAccount
├── State (current)
│   ├── IdleState
│   ├── AuthenticatedState
│   ├── TransactionState
│   └── OutOfServiceState
└── Transaction[]
```

## Usage Example

```python
# Initialize ATM
atm = ATM.get_instance()
bank = Bank()

# Create account
account = bank.create_account("123456", "1234", "checking", 1000.0)

# Customer interaction
atm.insert_card("123456")
atm.enter_pin("1234")
atm.check_balance()  # Returns 1000.0
atm.withdraw(200.0)  # Dispenses cash
atm.eject_card()
```

## Key Features

- ✅ Secure authentication
- ✅ Multiple account types
- ✅ Cash withdrawal with limits
- ✅ Deposit and transfer
- ✅ Transaction history
- ✅ Cash inventory management
- ✅ Session timeout
- ✅ Receipt generation
