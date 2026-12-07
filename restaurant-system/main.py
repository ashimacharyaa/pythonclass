from restaurant import Restaurant

from models.customer import Customer
from models.menu_item import MenuItem

from discounts.discount_strategy import (
    PercentageDiscount,
    FixedDiscount,
    NoDiscount
)

from payments.payment_methods import (
    CashPayment,
    EsewaPayment,
    CardPayment
)

from enums.category import Category
from enums.order_status import OrderStatus


def main():

    # 1. Create restaurant

    restaurant = Restaurant("Food Palace")

    # 2. Create menu items

    pizza = MenuItem(
        1, "Chicken Pizza", 600, Category.FOOD
    )

    burger = MenuItem(
        2, "Burger", 400, Category.FOOD
    )

    coffee = MenuItem(
        3, "Coffee", 150, Category.DRINKS
    )

    cake = MenuItem(
        4, "Chocolate Cake", 250, Category.DESSERT
    )

    # 3. Add items to restaurant menu

    restaurant.add_menu_item(pizza)
    restaurant.add_menu_item(burger)
    restaurant.add_menu_item(coffee)
    restaurant.add_menu_item(cake)

    # 4. Register customer

    customer = Customer(
        101,
        "Ashim",
        "ashim@gmail.com",
        "9800000000"
    )

    restaurant.register_customer(customer)

    # 5. Display menu

    restaurant.display_menu()

    # 6. Create order with 10% discount

    order = restaurant.create_order(
        customer,
        PercentageDiscount(10)
    )

    # 7. Add items to order

    order.add_item(pizza, 2)
    order.add_item(burger, 1)
    order.add_item(coffee, 2)

    # 8. Display receipt before payment

    order.display_receipt()

    # 9. Select payment method

    payment = EsewaPayment("9800000000")

    # Other options:
    # payment = CashPayment()
    # payment = CardPayment("Ashim")

    # 10. Process payment

    order.process_payment(payment)

    # 11. Update order status

    order.update_status(OrderStatus.PREPARING)

    print("\nYour order is being prepared!")

    order.update_status(OrderStatus.COMPLETED)

    print("\nYour order has been completed!")

    # 12. Display final receipt

    order.display_receipt()

    # 13. Display all orders

    restaurant.display_orders()


if __name__ == "__main__":
    main()