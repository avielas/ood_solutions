# Parking Lot System Design

## Problem Statement

Design a parking lot system that can handle multiple floors and different types of vehicles.

### Requirements

1. The parking lot should support multiple floors
2. Support different vehicle types: Car, Motorcycle, Bus
3. Different parking spot sizes: Motorcycle, Compact, Large
4. Implement park and unpark operations
5. Track availability of parking spots
6. Prevent parking the same vehicle twice
7. Vehicles should only fit in appropriate spot sizes

### Tasks

1. Design the classes and relationships
2. Implement the core functionality
3. Demonstrate usage with examples

## Solution

A multi-level parking lot system demonstrating object-oriented design principles.

## Features

- **Multi-Level**: Support for multiple parking floors
- **Vehicle Types**: Car, Motorcycle, Bus
- **Park/Unpark**: Vehicle parking and removal operations
- **Spot Management**: Different spot sizes (Motorcycle, Compact, Large)
- **Availability Tracking**: Find available spots by vehicle type
- **Duplicate Prevention**: Prevents parking same vehicle twice

## Core Classes

### Vehicle (Abstract Base Class)
- Base class for all vehicle types
- Tracks: license plate, color
- Abstract method: `can_fit(spot_type)`

### Car (extends Vehicle)
- Can fit in: Compact or Large spots
- Standard passenger vehicle

### Motorcycle (extends Vehicle)
- Can fit in: Motorcycle, Compact, or Large spots
- Smallest vehicle type

### Bus (extends Vehicle)
- Can fit in: Large spots only
- Largest vehicle type

### Spot
- Represents a parking spot
- Tracks: spot ID, type, occupancy status, parked vehicle
- Operations: park, unpark, check availability

### Level
- Represents a parking floor
- Contains: list of spots
- Operations: find spot, park vehicle, free spot

### ParkingLot
- Main interface for parking operations
- Contains: multiple levels
- Operations: park, unpark with duplicate prevention

## Design Patterns

- **Strategy**: Different vehicle types have different fitting strategies
- **Composite**: ParkingLot contains Levels, Levels contain Spots
- **Association**: Spot references Vehicle (not composition)

## Usage

```python
from parking_lot import ParkingLot
from level import Level
from spot import Spot
from spot_type import SpotType
from car import Car
from motorcycle import Motorcycle
from bus import Bus

# Create spots
spots = [
    Spot("1A", SpotType.MOTORCYCLE),
    Spot("1B", SpotType.COMPACT),
    Spot("1C", SpotType.LARGE)
]

# Create level and parking lot
level = Level(1, spots)
lot = ParkingLot([level])

# Create vehicles
car = Car("ABC123", "Blue")
moto = Motorcycle("XYZ789", "Red")

# Park vehicles
lot.park(car)      # Returns True
lot.park(moto)     # Returns True
lot.park(car)      # Returns False (duplicate prevention)

# Unpark vehicle
lot.unpark(car)    # Returns True
lot.park(car)      # Returns True (can park again after unpark)
```

## Relationships

- **Inheritance**: Car, Motorcycle, Bus inherit from Vehicle
- **Association**: Spot references Vehicle (vehicle exists independently)
- **Composition**: ParkingLot contains Levels, Level contains Spots
- **Aggregation**: Level manages collection of Spots
