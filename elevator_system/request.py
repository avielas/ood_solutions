from direction import Direction


class Request:
    def __init__(self, floor: int, direction: Direction = Direction.IDLE):
        self.floor = floor
        self.direction = direction
    
    def __eq__(self, other):
        if not isinstance(other, Request):
            return False
        return self.floor == other.floor
    
    def __hash__(self):
        return hash(self.floor)
    
    def __repr__(self):
        return f"Request(floor={self.floor}, direction={self.direction.name})"
