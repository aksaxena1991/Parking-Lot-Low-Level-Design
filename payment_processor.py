from enums import PaymentMode
from payment_strategy_factory import PaymentStrategyFactory


class PaymentProcessor:
    def process(self,amount:float,payment_mode:PaymentMode):
        strategy = PaymentStrategyFactory.get(payment_mode)
        return strategy.pay(amount)