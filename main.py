from enums import VehicleType, PricingStrategyType, PaymentMode
from gate import InGate, OutGate
from parking_floor import ParkingFloor
from parking_lot import ParkingLot
from parking_spot import ParkingSpot
from payment_processor import PaymentProcessor
from pricing_strategy_factory import PricingStrategyFactory
from vehicle_factory import VehicleFactory


def main():
    parkingLot = ParkingLot("Public Parking Lot")
    firstFloor = ParkingFloor("F1")
    secondFloor = ParkingFloor("F2")

    # firstFloor.add_parking_spot(ParkingSpot("F1S1",VehicleType.CAR))
    firstFloor.add_parking_spot(ParkingSpot("F1S1", VehicleType.BIKE))
    firstFloor.add_parking_spot(ParkingSpot("F1S2", VehicleType.BUS))
    firstFloor.add_parking_spot(ParkingSpot("F1S3", VehicleType.TRUCK))
    secondFloor.add_parking_spot(ParkingSpot("F2S1", VehicleType.CAR))
    secondFloor.add_parking_spot(ParkingSpot("F2S2", VehicleType.CAR))
    secondFloor.add_parking_spot(ParkingSpot("F2S3", VehicleType.CAR))
    


    parkingLot.add_floor(firstFloor)
    parkingLot.add_floor(secondFloor)

    in_gate = InGate("IN1")
    out_gate = OutGate("OUT1")

    parkingLot.add_in(in_gate)
    parkingLot.add_out(out_gate)

    vehicle = VehicleFactory.create("HR26EX2050",VehicleType.CAR)
    ticket = in_gate.generate_ticket(vehicle, secondFloor)
    print(ticket)

    pricing_strategy = PricingStrategyFactory.get(PricingStrategyType.TIME_BASED)
    payment_processor = PaymentProcessor()

    result = out_gate.process_exit(ticket, pricing_strategy, payment_processor, PaymentMode.CASH)
    print("Exit Result:", result)

if __name__ == "__main__":
    main()
