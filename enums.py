from enum import Enum, auto

class GateType(Enum):
    IN = auto()
    OUT = auto()


class PaymentMode(Enum):
    CASH = auto()
    UPI = auto()
    CREDIT = auto()
    DEBIT = auto()

class PaymentStatus(Enum):
    PENDING = auto()
    COMPLETED = auto()
    FAILED = auto()

class PricingStrategyType(Enum):
    TIME_BASED = auto()
    EVENT_BASED = auto()

class VehicleType(Enum):
    CAR = auto()
    BUS = auto()
    TRUCK = auto()
    BIKE = auto()