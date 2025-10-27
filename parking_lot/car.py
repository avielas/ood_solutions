from spot_type import SpotType
from vehicle import Vehicle


class Car(Vehicle):
    def get_required_spot(self):
        return 1

    def can_fit(self, spot_type: SpotType):
        return spot_type in {SpotType.COMPACT, SpotType.LARGE}
