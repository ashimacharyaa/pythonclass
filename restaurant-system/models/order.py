from datetime import datetime
from dataclasses import dataclass
from typing import List

from models.customer import Customer
from models.menu_item import MenuItem
from discounts.discount_strategy import (
    DiscountStrategy,
    NoDiscount
)
from enums.order_status import OrderStatus
from payments.payment import Payment


@dataclass
class OrderItem:
    menu_item: MenuItem
    quantity: int

    @property
    def total_price(self) -> float:
        return self.menu_item.price * self.quantity


class Order:

    _order_counter = 0
    TAX_RATE = 0.13

    def __init__(
        self,
        customer: Customer,
        discount_strategy: DiscountStrategy = None
    ):

        Order._order_counter += 1

        self._order_id = Order._order_counter
        self._customer = customer

        self._items: List[OrderItem] = []

        self._discount_strategy = (
            discount_strategy or NoDiscount()
        )

        self._created_at = datetime.now()
        self._status = OrderStatus.PENDING
        self._is_paid = False

    @property
    def order_id(self):
        return self._order_id

    @property
    def status(self):
        return self._status

    @property
    def subtotal(self) -> float:
        return sum(item.total_price for item in self._items)

    @property
    def discount_amount(self) -> float:
        return min(
            self._discount_strategy.calculate_discount(self.subtotal),
            self.subtotal
        )

    @property
    def taxable_amount(self) -> float:
        return self.subtotal - self.discount_amount

    @property
    def tax_amount(self) -> float:
        return self.taxable_amount * self.TAX_RATE

    @property
    def total_amount(self) -> float:
        return self.taxable_amount + self.tax_amount

    def add_item(self, menu_item: MenuItem, quantity: int):

        if self._status != OrderStatus.PENDING:
            raise ValueError("Cannot modify a confirmed order")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        for item in self._items:

            if item.menu_item.item_id == menu_item.item_id:
                item.quantity += quantity
                return

        self._items.append(
            OrderItem(menu_item, quantity)
        )

    def remove_item(self, item_id: int):

        if self._status != OrderStatus.PENDING:
            raise ValueError("Cannot modify a confirmed order")

        for item in self._items:

            if item.menu_item.item_id == item_id:
                self._items.remove(item)
                return

        raise ValueError("Item not found in order")

    def process_payment(self, payment_method: Payment):

        if self._status != OrderStatus.PENDING:
            raise ValueError("Order is not awaiting payment")

        if not self._items:
            raise ValueError("Cannot pay for an empty order")

        successful = payment_method.process_payment(
            self.total_amount
        )

        if successful:
            self._is_paid = True
            self._status = OrderStatus.CONFIRMED

            print("Order confirmed successfully!")

        else:
            print("Payment failed!")

        return successful

    def update_status(self, new_status: OrderStatus):

        allowed_transitions = {
            OrderStatus.PENDING: [OrderStatus.CANCELLED],
            OrderStatus.CONFIRMED: [
                OrderStatus.PREPARING,
                OrderStatus.CANCELLED
            ],
            OrderStatus.PREPARING: [
                OrderStatus.COMPLETED
            ],
            OrderStatus.COMPLETED: [],
            OrderStatus.CANCELLED: []
        }

        if new_status not in allowed_transitions[self._status]:
            raise ValueError(
                f"Cannot change {self._status.value} "
                f"to {new_status.value}"
            )

        if new_status == OrderStatus.CANCELLED and self._is_paid:
            raise ValueError(
                "Paid orders require a refund before cancellation"
            )

        self._status = new_status

    def display_receipt(self):

        print("\n" + "=" * 40)
        print("             ORDER RECEIPT")
        print("=" * 40)

        print(f"Order ID: {self._order_id}")
        print(f"Customer: {self._customer.name}")
        print(
            f"Date: {self._created_at.strftime('%Y-%m-%d %H:%M')}"
        )

        print("-" * 40)

        for item in self._items:

            print(
                f"{item.quantity}x "
                f"{item.menu_item.name:<18} "
                f"Rs. {item.total_price:.2f}"
            )

        print("-" * 40)

        print(f"{'Subtotal:':<25} Rs. {self.subtotal:.2f}")

        print(
            f"{'Discount:':<25} "
            f"-Rs. {self.discount_amount:.2f}"
        )

        print(
            f"{'Tax (13%):':<25} "
            f"Rs. {self.tax_amount:.2f}"
        )

        print("-" * 40)

        print(
            f"{'Total:':<25} "
            f"Rs. {self.total_amount:.2f}"
        )

        print("-" * 40)

        print(f"Order Status: {self._status.value}")
        print("=" * 40)