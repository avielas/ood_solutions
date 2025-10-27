from spot_type import SpotType
from vehicle import Vehicle


class Bus(Vehicle):
    def get_required_spot(self):
        return 5

    def can_fit(self, spot_type: SpotType):
        return spot_type == SpotType.LARGE
