from spot_type import SpotType
from spot import Spot
from level import Level
from parking_lot import ParkingLot
from car import Car
from motorcycle import Motorcycle
from bus import Bus


def main():
    # Create spots per level
    level1_spots = [
        Spot("1A", SpotType.MOTORCYCLE),
        Spot("1B", SpotType.COMPACT),
        Spot("1C", SpotType.LARGE),
    ]
    level2_spots = [
        Spot("2A", SpotType.LARGE),
        Spot("2B", SpotType.LARGE),
        Spot("2C", SpotType.COMPACT),
    ]

    # Create levels and parking lot
    level1 = Level(1, level1_spots)
    level2 = Level(2, level2_spots)
    lot = ParkingLot([level1, level2])

    # Vehicles
    car = Car("CAR123", "Blue")
    moto = Motorcycle("MOTO99", "Red")
    bus = Bus("BUS42", "Yellow")

    # Parking simulation
    print("Car parked:", lot.park(car))
    print("Motorcycle parked:", lot.park(moto))
    print("Bus parked:", lot.park(bus))

    # Test duplicate parking prevention
    print("Car parked again:", lot.park(car))  # Should be False

    # Unparking
    lot.unpark(car)
    print("Car unparked!")
    
    # Now car can be parked again
    print("Car parked after unpark:", lot.park(car))  # Should be True


if __name__ == "__main__":
    main()
