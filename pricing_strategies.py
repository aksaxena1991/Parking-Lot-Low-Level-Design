class PricingStrategy:
    def calculate_price(self,duration):
        raise NotImplementedError

class TimeBasedPricingStrategy(PricingStrategy):
    def calculate_price(self,duration):
        return duration * 10

class EventBasedPricingStrategy(PricingStrategy):
    def calculate_price(self,duration):
        return duration * 100