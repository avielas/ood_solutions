from typing import List, Optional
from elevator import Elevator
from direction import Direction


class ElevatorController:
    def __init__(self, elevators: List[Elevator]):
        self.elevators = elevators
    
    def assign_request(self, floor: int, direction: Direction) -> Optional[Elevator]:
        """Assign request to optimal elevator using scheduling algorithm"""
        best_elevator = None
        min_distance = float('inf')
        
        # Priority 1: Elevators moving in same direction and haven't passed the floor
        for elevator in self.elevators:
            if elevator.state.name == "MAINTENANCE":
                continue
            
            if elevator.direction == direction:
                if direction == Direction.UP and elevator.current_floor <= floor:
                    distance = floor - elevator.current_floor
                    if distance < min_distance:
                        min_distance = distance
                        best_elevator = elevator
                elif direction == Direction.DOWN and elevator.current_floor >= floor:
                    distance = elevator.current_floor - floor
                    if distance < min_distance:
                        min_distance = distance
                        best_elevator = elevator
        
        if best_elevator:
            return best_elevator
        
        # Priority 2: Idle elevators
        for elevator in self.elevators:
            if elevator.state.name == "MAINTENANCE":
                continue
            
            if elevator.direction == Direction.IDLE:
                distance = abs(elevator.current_floor - floor)
                if distance < min_distance:
                    min_distance = distance
                    best_elevator = elevator
        
        if best_elevator:
            return best_elevator
        
        # Priority 3: Any available elevator (nearest)
        for elevator in self.elevators:
            if elevator.state.name == "MAINTENANCE":
                continue
            
            distance = abs(elevator.current_floor - floor)
            if distance < min_distance:
                min_distance = distance
                best_elevator = elevator
        
        return best_elevator
    
    def move_all(self):
        """Move all elevators one step"""
        for elevator in self.elevators:
            if elevator.state.name != "MAINTENANCE":
                elevator.move()
