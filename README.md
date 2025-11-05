# Object-Oriented Design Solutions

This repository contains solutions to common Object-Oriented Design (OOD) interview questions with complete implementations and UML diagrams.

## 📋 Problems Solved

### 1. [Parking Lot System](./parking_lot/)
Design a parking lot system that supports multiple floors, different vehicle types, and parking spot management.

**Key Features:**
- Multi-floor support
- Vehicle types: Car, Motorcycle, Bus
- Park/unpark functionality
- Availability tracking
- Full lot detection

### 2. [File System](./file_system/)
Design an in-memory file system with file and directory operations.

**Key Features:**
- Create/delete files and directories
- Read/write file content
- List directory contents
- Search files by extension
- Path resolution (absolute, relative)
- Singleton pattern

### 3. [Elevator Control System](./elevator_system/)
Design an elevator control system for a multi-floor building with efficient request handling.

**Key Features:**
- Multiple elevator management
- Internal and external requests
- Smart scheduling algorithm
- State tracking (moving, stopped, maintenance)
- Emergency stop functionality
- Real-time status monitoring

### 4. [Vending Machine](./vending_machine/)
Design a vending machine with product management, payment processing, and state-based operations.

**Key Features:**
- Product inventory management
- Multiple payment methods (cash, card)
- State pattern for operation flow
- Change calculation and return
- Transaction cancellation
- Out-of-stock handling

### 5. [ATM System](./atm_system/)
Design an ATM (Automated Teller Machine) with secure authentication and banking operations.

**Key Features:**
- Card and PIN authentication
- Multiple account types (Checking, Savings)
- Cash withdrawal with denomination management
- Deposit and transfer operations
- Daily withdrawal limits
- Transaction history
- Cash inventory tracking

### 6. [Library Management System](./library_system/)
Design a library management system for book borrowing, member management, and catalog operations.

**Key Features:**
- Book catalog with search functionality
- Member registration and management
- Borrow/return operations
- Due date tracking and fines
- Multiple copies of books
- Book reservation
- Transaction history

## 🎯 Design Principles

Each solution demonstrates core OOP principles:
- **Inheritance** - Base classes with specialized implementations
- **Encapsulation** - Data hiding and controlled access
- **Abstraction** - Abstract classes and interfaces
- **Composition** - Complex objects built from simpler ones

## 📁 Structure

```
ood_solutions/
├── parking_lot/          # Parking lot system
│   ├── README.md         # Problem description & solution
│   ├── *.py             # Python implementation
│   └── *.puml           # UML diagrams
├── file_system/          # File system design
│   ├── README.md         # Problem description & solution
│   └── *.py             # Python implementation
├── elevator_system/      # Elevator control system
│   ├── README.md         # Problem description & solution
│   ├── *.py             # Python implementation
│   └── *.puml           # UML diagrams
├── vending_machine/      # Vending machine system
│   ├── README.md         # Problem description & solution
│   ├── *.py             # Python implementation
│   └── *.puml           # UML diagrams
├── atm_system/           # ATM system
│   ├── README.md         # Problem description & solution
│   ├── *.py             # Python implementation
│   └── *.puml           # UML diagrams
├── library_system/       # Library management system
│   ├── README.md         # Problem description & solution
│   ├── *.py             # Python implementation
│   └── *.puml           # UML diagrams
└── README.md            # This file
```

## 🚀 Getting Started

Each problem includes:
- Problem statement
- Solution approach
- UML class diagrams
- Complete Python implementation
- Usage examples

Navigate to individual folders for detailed solutions.