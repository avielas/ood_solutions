# Parking Lot System Design

## Question

**Interviewer:**
Alright Aviel, let's design a Parking Lot System.

Your task is to design the classes and relationships for a parking lot that supports multiple floors, different vehicle types (like cars, motorcycles, buses), and different parking spot sizes.

We should be able to:

- Park and unpark vehicles
- Track availability
- Know when the lot is full

You don't need to worry about payment or entry gates right now — just focus on the core design.

## Solution

The design uses a hierarchical structure with clear separation of concerns:

- **Vehicle hierarchy**: Abstract `Vehicle` class with concrete implementations (`Car`, `Motorcycle`, `Bus`)
- **ParkingSpot**: Manages individual spot state and vehicle compatibility
- **Floor**: Contains multiple spots and handles floor-level operations
- **ParkingLot**: Main system controller managing multiple floors

Key design patterns:
- **Inheritance**: Vehicle types extend base Vehicle class
- **Composition**: ParkingLot → Floors → ParkingSpots
- **Encapsulation**: Each class manages its own state
- **Abstraction**: Vehicle as abstract base class

✅ **Highlights:**
- Fully modular (each class isolated)
- Demonstrates inheritance, abstraction, encapsulation, and composition
- Easy to extend (e.g., add EV spots, new vehicle types, payments, etc.)
