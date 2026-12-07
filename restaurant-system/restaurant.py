from models.customer import Customer
from models.menu_item import MenuItem
from models.order import Order
from enums.category import Category


class Restaurant:

    def __init__(self, name: str):

        self.name = name

        self._menu = []
        self._customers = []
        self._orders = []

    def add_menu_item(self, item: MenuItem):

        if any(
            existing.item_id == item.item_id
            for existing in self._menu
        ):
            raise ValueError("Menu item ID already exists")

        self._menu.append(item)

    def register_customer(self, customer: Customer):

        if any(
            existing.customer_id == customer.customer_id
            for existing in self._customers
        ):
            raise ValueError("Customer ID already exists")

        self._customers.append(customer)

    def create_order(self, customer: Customer, discount=None):

        if customer not in self._customers:
            raise ValueError("Customer is not registered")

        order = Order(customer, discount)

        self._orders.append(order)

        return order

    def display_menu(self):

        print(f"\n===== {self.name} MENU =====")

        for category in Category:

            print(f"\n{category.value.upper()}")

            for item in self._menu:

                if item.category == category:
                    item.display_info()

    def search_menu(self, name: str):

        results = [
            item for item in self._menu
            if name.lower() in item.name.lower()
        ]

        if not results:
            print("No matching menu items found")
            return

        for item in results:
            item.display_info()

    def display_orders(self):

        print("\n===== ALL ORDERS =====")

        for order in self._orders:

            print(
                f"Order ID: {order.order_id} | "
                f"Status: {order.status.value}"
            )

    def display_orders_by_status(self, status):

        for order in self._orders:

            if order.status == status:
                print(
                    f"Order ID: {order.order_id} | "
                    f"Customer: {order._customer.name}"
                )