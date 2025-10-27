from abc import ABC,abstractmethod
from spot_type import SpotType


class Vehicle(ABC):
    def __init__(self, id: str, color: str):
        self.id = id
        self.color = color

    @abstractmethod
    def get_required_spot(self):
        raise NotImplementedError("Subclasses must implement get_required_spot method")

    @abstractmethod
    def can_fit(self, spot_type: SpotType):
        raise NotImplementedError("Subclasses must implement can_fit method")
