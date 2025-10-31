from typing import List

from level import Level
from vehicle import Vehicle


class ParkingLot:
    def __init__(self, levels: List[Level]):
        self.levels = levels

    def park(self, vehicle: Vehicle):
        # Check if vehicle is already parked
        for level in self.levels:
            for spot in level.spots:
                if spot.vehicle == vehicle:
                    return False
        
        # Find available spot
        for level in self.levels:
            if level.park_vehicle(vehicle):
                return True
        return False

    def unpark(self, vehicle: Vehicle):
        for level in self.levels:
            if level.free_spot(vehicle):
                return True
        return False
