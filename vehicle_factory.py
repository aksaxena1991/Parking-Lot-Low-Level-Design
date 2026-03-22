import vehicle
from enums import VehicleType
from vehicle import Bus, Car,Truck, Bike


class VehicleFactory:
    _vehicleMap = {
        VehicleType.CAR: Car,
        VehicleType.BUS: Bus,
        VehicleType.TRUCK: Truck,
        VehicleType.BIKE: Bike,


    }
    @staticmethod
    def create(number:str,trans:VehicleType):
        vehicle_class = VehicleFactory._vehicleMap.get(trans)
        if not vehicle_class:
            raise ValueError(f"Unsupported vehicle type: {trans}")
        return vehicle_class(number)