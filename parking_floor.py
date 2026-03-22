from enums import VehicleType
from parking_spot import ParkingSpot


class ParkingFloor:
    def __init__(self, floor_id:str):
        self.floor_id = floor_id
        self.parking_spots = []

    def add_parking_spot(self, parking_spot:ParkingSpot):
        self.parking_spots.append(parking_spot)

    def get_free_parking_spot(self, vehicle_type:VehicleType):
        for spot in self.parking_spots:
            if spot.is_free and spot.vehicle_type == vehicle_type:
                return spot

        return None
    def __repr__(self):
        return f"Parking Floor {self.floor_id}"