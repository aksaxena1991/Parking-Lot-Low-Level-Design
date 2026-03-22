from enums import VehicleType


class ParkingLot:
    def __init__(self, name:str):
        self._name = name
        self.floors = []
        self.entry_gates = []
        self.exit_gates = []

    def add_floor(self, floor):
        self.floors.append(floor)
    def add_in(self, in_gate):
        self.entry_gates.append(in_gate)
    def add_out(self, out_gate):
        self.exit_gates.append(out_gate)

    def get_free_spots(self, vehicle_type:VehicleType):
        for floor in self.floors:
            spot = floor.get_free_spot(vehicle_type)
            if spot is not None:
                return spot
        return None
    def __repr__(self):
        return f"ParkingLot({self._name})"