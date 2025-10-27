from spot_type import SpotType
from vehicle import Vehicle

class Motorcycle(Vehicle):
    def get_required_spot(self):
        return 1

    def can_fit(self, spot_type: SpotType):
        return True