from direction import Direction
from elevator_state import ElevatorState
from request import Request


class Elevator:
    def __init__(self, elevator_id: int, min_floor: int, max_floor: int):
        self.id = elevator_id
        self.current_floor = 1
        self.direction = Direction.IDLE
        self.state = ElevatorState.STOPPED
        self.min_floor = min_floor
        self.max_floor = max_floor
        self.requests = set()
        self.door_open = False
    
    def add_request(self, floor: int):
        if self.min_floor <= floor <= self.max_floor:
            self.requests.add(floor)
            return True
        return False
    
    def has_requests(self) -> bool:
        return len(self.requests) > 0
    
    def process_current_floor(self):
        """Check if elevator should stop at current floor"""
        if self.current_floor in self.requests:
            self.requests.remove(self.current_floor)
            self.open_door()
            return True
        return False
    
    def open_door(self):
        self.door_open = True
        self.state = ElevatorState.STOPPED
    
    def close_door(self):
        self.door_open = False
    
    def move(self):
        """Move elevator one floor in current direction"""
        if self.door_open:
            self.close_door()
        
        if not self.has_requests():
            self.direction = Direction.IDLE
            self.state = ElevatorState.STOPPED
            return
        
        self._update_direction()
        
        if self.direction == Direction.UP and self.current_floor < self.max_floor:
            self.current_floor += 1
            self.state = ElevatorState.MOVING
        elif self.direction == Direction.DOWN and self.current_floor > self.min_floor:
            self.current_floor -= 1
            self.state = ElevatorState.MOVING
        
        self.process_current_floor()
    
    def _update_direction(self):
        """Determine direction based on pending requests"""
        if not self.requests:
            self.direction = Direction.IDLE
            return
        
        has_up = any(floor > self.current_floor for floor in self.requests)
        has_down = any(floor < self.current_floor for floor in self.requests)
        
        if self.direction == Direction.UP or self.direction == Direction.IDLE:
            if has_up:
                self.direction = Direction.UP
            elif has_down:
                self.direction = Direction.DOWN
        elif self.direction == Direction.DOWN:
            if has_down:
                self.direction = Direction.DOWN
            elif has_up:
                self.direction = Direction.UP
    
    def emergency_stop(self):
        self.state = ElevatorState.MAINTENANCE
        self.direction = Direction.IDLE
        self.requests.clear()
    
    def __repr__(self):
        return f"Elevator(id={self.id}, floor={self.current_floor}, direction={self.direction.name}, requests={sorted(self.requests)})"
