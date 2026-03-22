from vehicle import Vehicle
from datetime import datetime

class Ticket:
    def __init__(self, ticket_id:str, vehicle:Vehicle, spot):
        self.ticket_id = ticket_id
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = datetime.now()
        self.exit_time = None

    def __repr__(self):
        return f"Ticket({self.ticket_id}, {self.vehicle.number}, {self.spot})"

    def close_ticket(self):
        self.exit_time = datetime.now()

    def get_duration(self):
        end_time = self.exit_time or datetime.now()
        return (end_time - self.entry_time).total_seconds() / 3600