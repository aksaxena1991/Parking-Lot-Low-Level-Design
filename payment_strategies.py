from enum import Enum


class PaymentStrategy:
    def pay(self,amount):
        raise NotImplementedError

class CashPaymentStrategy(PaymentStrategy):
    def pay(self,amount):
        return f"Paid {amount} via cash"

class CreditPaymentStrategy(PaymentStrategy):
    def pay(self,amount):
        return f"Paid {amount} via credit card"

class DebitPaymentStrategy(PaymentStrategy):
    def pay(self,amount):
        return f"Paid {amount} via credit card"

class UPIPaymentStrategy(PaymentStrategy):
    def pay(self,amount):
        return f"Paid {amount} via UPI"