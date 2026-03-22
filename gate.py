import uuid

from enums import GateType, PaymentMode
from parking_floor import ParkingFloor
from payment_processor import PaymentProcessor
from pricing_strategies import PricingStrategy
from ticket import Ticket
from vehicle import Vehicle


class Gate:
    def __init__(self, gate_id:str, gate_type:GateType):
        self.gate_id = gate_id
        self.gate_type = gate_type


class InGate(Gate):
    def __init__(self, gate_id:str):
        super().__init__(gate_id,GateType.IN)

    
    def generate_ticket(self, vehicle:Vehicle,parking_floor:ParkingFloor):
        spot = parking_floor.get_free_parking_spot(vehicle.vehicle_type)
        if not spot:
            raise Exception(f"No spot found for vehicle {vehicle.vehicle_type}")
        spot.assign_vehicle(vehicle)

        ticket =Ticket(ticket_id= str(uuid.uuid4()),
            vehicle= vehicle,spot=spot)
        return ticket

class OutGate(Gate):
    def __init__(self, gate_id:str):
        super().__init__(gate_id,GateType.OUT)

    
    def process_exit(self, ticket: Ticket, pricing_strategy: PricingStrategy, payment_processor: PaymentProcessor, payment_mode: PaymentMode):
        ticket.close_ticket()

        duration = ticket.get_duration()
        amount = pricing_strategy.calculate_price(duration)
        payment_result = payment_processor.process(amount, payment_mode)
        ticket.spot.remove_vehicle(ticket.vehicle)
        return {
            "amount": amount,
            "payment": payment_result,
            "duration": duration,
        }

