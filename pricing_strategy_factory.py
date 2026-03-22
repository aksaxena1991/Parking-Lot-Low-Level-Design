from enums import PricingStrategyType
from pricing_strategies import TimeBasedPricingStrategy, EventBasedPricingStrategy


class PricingStrategyFactory:
    _strategies = {
        PricingStrategyType.TIME_BASED: TimeBasedPricingStrategy,
        PricingStrategyType.EVENT_BASED: EventBasedPricingStrategy,
    }

    @staticmethod
    def get(strategy_type:PricingStrategyType):
        strategy_class = PricingStrategyFactory._strategies.get(strategy_type)
        if not strategy_class:
            raise ValueError(f"Unsupported pricing strategy type: {strategy_type}")
        return strategy_class()