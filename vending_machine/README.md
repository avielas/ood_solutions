# Vending Machine Design

## Problem Statement

Design a vending machine that can:
- Display available products with prices
- Accept multiple payment methods (cash, card)
- Dispense products
- Return change
- Handle inventory management
- Track transactions

## Requirements

1. **Product Management**
   - Each product has name, price, and quantity
   - Support multiple product types
   - Track inventory levels

2. **Payment Processing**
   - Accept cash (coins and bills)
   - Accept card payments
   - Calculate and return change
   - Handle insufficient funds

3. **State Management**
   - Idle state
   - Product selection state
   - Payment state
   - Dispensing state

4. **Operations**
   - Select product
   - Insert money/pay
   - Dispense product
   - Return change
   - Cancel transaction
   - Restock products

## Design Approach

### Key Classes

1. **VendingMachine** - Main controller managing states and operations
2. **Product** - Represents items for sale
3. **Inventory** - Manages product stock
4. **Payment** - Abstract payment handler
5. **CashPayment** / **CardPayment** - Concrete payment implementations
6. **State** - Abstract state for state pattern
7. **Transaction** - Records purchase details

### Design Patterns Used

- **State Pattern** - Manages vending machine states
- **Strategy Pattern** - Different payment methods
- **Singleton Pattern** - Single vending machine instance

## Class Diagram

```
VendingMachine
├── Inventory
│   └── Product[]
├── State (current)
│   ├── IdleState
│   ├── SelectionState
│   ├── PaymentState
│   └── DispensingState
└── Payment
    ├── CashPayment
    └── CardPayment
```

## Usage Example

```python
# Initialize vending machine
vm = VendingMachine.get_instance()

# Add products
vm.add_product("Coke", 1.50, 10)
vm.add_product("Chips", 2.00, 5)

# Customer interaction
vm.select_product("Coke")
vm.insert_cash(2.00)
vm.dispense()  # Returns product and 0.50 change
```

## Key Features

- ✅ Multiple product support
- ✅ Cash and card payments
- ✅ Automatic change calculation
- ✅ Inventory tracking
- ✅ State-based operation flow
- ✅ Transaction history
- ✅ Out-of-stock handling
