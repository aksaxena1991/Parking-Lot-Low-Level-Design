from enums import VehicleType
from vehicle import Vehicle


class ParkingSpot:
    def __init__(self, spot_id:str, vehicle_type:VehicleType):
        self.spot_id = spot_id
        self.vehicle_type = vehicle_type
        self.is_free = True
        self.vehicle = None

    def assign_vehicle(self, vehicle:Vehicle):
        if not self.is_free:
            raise Exception("Parking spot is already occupied")
        if vehicle.vehicle_type != self.vehicle_type:
            raise Exception(f"Parking spot is not for {self.vehicle_type} type of vehicle")
        self.vehicle = vehicle
        self.is_free = False

    def remove_vehicle(self, vehicle: Vehicle):
        if self.vehicle == vehicle:
            self.is_free = True
            self.vehicle = None
        else:
            raise Exception("Vehicle not found in this parking spot")

    def __repr__(self):
        return f"Parking spot {self.spot_id} {self.vehicle_type} {self.is_free}"
