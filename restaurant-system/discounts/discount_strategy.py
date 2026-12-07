from abc import ABC, abstractmethod


class DiscountStrategy(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def calculate_discount(self, subtotal: float) -> float:
        pass


class NoDiscount(DiscountStrategy):

    @property
    def name(self):
        return "No Discount"

    def calculate_discount(self, subtotal: float) -> float:
        return 0.0


class PercentageDiscount(DiscountStrategy):

    def __init__(self, percentage: float):
        if not 0 <= percentage <= 100:
            raise ValueError("Percentage must be between 0 and 100")

        self.percentage = percentage

    @property
    def name(self):
        return f"{self.percentage}% Discount"

    def calculate_discount(self, subtotal: float) -> float:
        return subtotal * (self.percentage / 100)


class FixedDiscount(DiscountStrategy):

    def __init__(self, amount: float):
        if amount < 0:
            raise ValueError("Discount cannot be negative")

        self.amount = amount

    @property
    def name(self):
        return f"Rs. {self.amount:.2f} Fixed Discount"

    def calculate_discount(self, subtotal: float) -> float:
        return min(self.amount, subtotal)