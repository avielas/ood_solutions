from typing import List, Dict
from elevator import Elevator
from elevator_controller import ElevatorController
from direction import Direction


class Building:
    def __init__(self, num_floors: int, num_elevators: int, min_floor: int = 1):
        self.num_floors = num_floors
        self.min_floor = min_floor
        self.max_floor = min_floor + num_floors - 1
        
        self.elevators = [
            Elevator(i, self.min_floor, self.max_floor) 
            for i in range(num_elevators)
        ]
        self.controller = ElevatorController(self.elevators)
    
    def request_elevator(self, floor: int, direction: str) -> bool:
        """External request from a floor (up/down button)"""
        if not (self.min_floor <= floor <= self.max_floor):
            return False
        
        dir_enum = Direction.UP if direction.upper() == "UP" else Direction.DOWN
        elevator = self.controller.assign_request(floor, dir_enum)
        
        if elevator:
            elevator.add_request(floor)
            return True
        return False
    
    def step(self):
        """Simulate one time step - move all elevators"""
        self.controller.move_all()
    
    def get_elevator_status(self, elevator_id: int) -> Dict:
        """Get status of specific elevator"""
        if 0 <= elevator_id < len(self.elevators):
            elevator = self.elevators[elevator_id]
            return {
                'id': elevator.id,
                'floor': elevator.current_floor,
                'direction': elevator.direction.name,
                'state': elevator.state.name,
                'door_open': elevator.door_open,
                'requests': sorted(elevator.requests)
            }
        return {}
    
    def get_all_status(self) -> List[Dict]:
        """Get status of all elevators"""
        return [self.get_elevator_status(i) for i in range(len(self.elevators))]
    
    def emergency_stop_all(self):
        """Emergency stop all elevators"""
        for elevator in self.elevators:
            elevator.emergency_stop()
