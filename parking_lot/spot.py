from typing import Optional

from vehicle import Vehicle
from spot_type import SpotType


class Spot:
    def __init__(self, spot_id: str, spot_type: SpotType):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.is_empty = True
        self.vehicle: Optional[Vehicle] = None
    
    def can_fit_vehicle(self, vehicle: Vehicle):
        return self.is_empty and vehicle.can_fit(self.spot_type)

    def park(self, vehicle: Vehicle):
        if self.can_fit_vehicle(vehicle):
            self.vehicle = vehicle
            self.is_empty = False
            return True
        return False

    def unpark(self):
        self.is_empty = True
        self.vehicle = None
