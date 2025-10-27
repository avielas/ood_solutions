from typing import List, Optional

from vehicle import Vehicle
from spot import Spot


class Level:
    def __init__(self, level_id: int, spots: List[Spot]):
        self.level_id = level_id
        self.spots = spots

    def find_spot(self, vehicle: Vehicle) -> Optional[Spot]:
        for spot in self.spots:
            if vehicle.can_fit(spot.spot_type):
                return spot
        return None

    def park_vehicle(self, vehicle: Vehicle) -> bool:
        spot = self.find_spot(vehicle)
        if spot:
            return spot.park(vehicle)
        return False

    def free_spot(self, vehicle: Vehicle) -> bool:
        for spot in self.spots:
            if spot.vehicle == vehicle:
                spot.unpark()
                return True
        return False
