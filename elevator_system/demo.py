from building import Building


def print_status(building: Building):
    """Print status of all elevators"""
    print("\n" + "="*60)
    for status in building.get_all_status():
        print(f"Elevator {status['id']}: Floor {status['floor']}, "
              f"Direction: {status['direction']}, State: {status['state']}, "
              f"Requests: {status['requests']}")
    print("="*60)


def main():
    # Create building with 10 floors and 3 elevators
    building = Building(num_floors=10, num_elevators=3)
    
    print("Initial State:")
    print_status(building)
    
    # Scenario 1: External requests from different floors
    print("\n--- Scenario 1: External Requests ---")
    building.request_elevator(floor=5, direction="UP")
    building.request_elevator(floor=3, direction="DOWN")
    building.request_elevator(floor=8, direction="UP")
    print("Requested: Floor 5 UP, Floor 3 DOWN, Floor 8 UP")
    print_status(building)
    
    # Scenario 2: Internal requests (passengers select destination)
    print("\n--- Scenario 2: Internal Requests ---")
    building.elevators[0].add_request(7)
    building.elevators[1].add_request(1)
    print("Elevator 0 -> Floor 7, Elevator 1 -> Floor 1")
    print_status(building)
    
    # Simulate movement
    print("\n--- Simulating Movement (10 steps) ---")
    for step in range(10):
        building.step()
        if step % 3 == 0:
            print(f"\nAfter step {step + 1}:")
            print_status(building)
    
    # Scenario 3: Emergency stop
    print("\n--- Scenario 3: Emergency Stop ---")
    building.emergency_stop_all()
    print("Emergency stop activated!")
    print_status(building)


if __name__ == "__main__":
    main()
