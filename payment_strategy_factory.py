from enums import PaymentMode
from payment_strategies import UPIPaymentStrategy, CashPaymentStrategy, DebitPaymentStrategy, CreditPaymentStrategy


class PaymentStrategyFactory:
    _strategies = {
        PaymentMode.UPI: UPIPaymentStrategy,
        PaymentMode.CASH: CashPaymentStrategy,
        PaymentMode.DEBIT: DebitPaymentStrategy,
        PaymentMode.CREDIT: CreditPaymentStrategy,
    }

    @staticmethod
    def get(mode: PaymentMode):
        strategy_class = PaymentStrategyFactory._strategies.get(mode)
        if not strategy_class:
            raise ValueError(f"Unsupported payment mode {mode}")
        return strategy_class()