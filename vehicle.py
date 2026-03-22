from enums import VehicleType


class Vehicle:
    def __init__(self, number:str, vehicle_type:VehicleType):
        self.number = number
        self.vehicle_type = vehicle_type

    def __repr__(self):
        return f"{self.__class__.__name__} number={self.number}"


class Car(Vehicle):
    def __init__(self, number:str):
        super().__init__(number, VehicleType.CAR)

class Truck(Vehicle):
    def __init__(self, number:str):
        super().__init__(number, VehicleType.TRUCK)

class Bus(Vehicle):
    def __init__(self, number:str):
        super().__init__(number, VehicleType.BUS)

class Bike(Vehicle):
    def __init__(self, number:str):
        super().__init__(number, VehicleType.BIKE)