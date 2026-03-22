from enums import VehicleType, PricingStrategyType
from gate import InGate, OutGate
from parking_floor import ParkingFloor
from parking_lot import ParkingLot
from parking_spot import ParkingSpot
from payment_processor import PaymentProcessor
from payment_strategies import CashPaymentStrategy
from pricing_strategy_factory import PricingStrategyFactory
from vehicle import Vehicle
from vehicle_factory import VehicleFactory


def main():
    parkingLot = ParkingLot("My Parking Lot")
    firstFloor = ParkingFloor("F1")

    firstFloor.add_parking_spot(ParkingSpot("F1S1",VehicleType.CAR))
    firstFloor.add_parking_spot(ParkingSpot("F1S2", VehicleType.BIKE))
    firstFloor.add_parking_spot(ParkingSpot("F1S3", VehicleType.BUS))
    firstFloor.add_parking_spot(ParkingSpot("F1S4", VehicleType.TRUCK))

    parkingLot.add_floor(firstFloor)

    in_gate = InGate("IN1")
    out_gate = OutGate("OUT1")

    parkingLot.add_in(in_gate)
    parkingLot.add_out(out_gate)

    vehicle = VehicleFactory.create("HR26EX2050",VehicleType.CAR)
    ticket = in_gate.generate_ticket(vehicle, firstFloor)
    print(ticket)

    pricing_strategy = PricingStrategyFactory.get(PricingStrategyType.TIME_BASED)

    result = out_gate.process_exit(ticket, pricing_strategy, CashPaymentStrategy())
    print("Exit Result:", result)

if __name__ == "__main__":
    main()
