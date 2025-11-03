# Elevator Control System

## Problem Statement

Design an elevator control system for a multi-floor building that efficiently handles passenger requests.

### Requirements

1. Support multiple elevators in a building
2. Handle floor requests from inside elevators (destination floors)
3. Handle external requests from floors (up/down buttons)
4. Implement efficient elevator scheduling algorithm
5. Track elevator state (moving up/down, idle, door open/closed)
6. Support emergency stop functionality
7. Display current floor and direction

### Tasks

1. Design the classes and relationships
2. Implement the core functionality
3. Demonstrate usage with examples

## Solution

An elevator control system demonstrating object-oriented design principles with efficient request handling.

## Features

- **Multiple Elevators**: Manage multiple elevators in a building
- **Request Handling**: Internal (destination) and external (floor call) requests
- **Smart Scheduling**: Assign requests to optimal elevator
- **State Management**: Track elevator position, direction, and door status
- **Emergency Control**: Stop elevators in emergency situations

## Core Classes

### Direction (Enum)
- UP, DOWN, IDLE

### ElevatorState (Enum)
- MOVING, STOPPED, MAINTENANCE

### Request
- Represents a floor request
- Tracks: floor number, direction (for external requests)

### Elevator
- Individual elevator unit
- Operations: move, open/close doors, add requests
- Tracks: current floor, direction, state, pending requests

### ElevatorController
- Manages all elevators in the building
- Assigns requests to optimal elevator
- Scheduling algorithm: nearest elevator moving in same direction

### Building
- Main interface for the system
- Coordinates between floors and elevators
- Handles external floor requests

## Design Patterns

- **Strategy**: Different scheduling algorithms can be implemented
- **State**: Elevator behavior changes based on current state
- **Observer**: Elevators notify controller of state changes (implicit)

## Scheduling Algorithm

When a floor request is made:
1. Find elevators moving in the requested direction
2. Select the nearest one that hasn't passed the floor
3. If none available, select the nearest idle elevator
4. If all busy, select the nearest elevator overall

## Usage

```python
from building import Building

# Create building with 10 floors and 3 elevators
building = Building(num_floors=10, num_elevators=3)

# External request: someone on floor 5 wants to go up
building.request_elevator(floor=5, direction="UP")

# Internal request: passenger in elevator 0 wants floor 8
building.elevators[0].add_destination(8)

# Process requests (simulate time steps)
building.step()  # Move elevators one floor

# Get elevator status
status = building.get_elevator_status(0)
print(f"Elevator 0: Floor {status['floor']}, Direction: {status['direction']}")

# Emergency stop
building.emergency_stop_all()
```

## Relationships

- **Composition**: Building contains Elevators and ElevatorController
- **Aggregation**: Elevator manages Request objects
- **Dependency**: ElevatorController depends on Elevator state
