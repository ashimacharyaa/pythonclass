from enums.category import Category

class MenuItem:

    def __init__(self, item_id: int, name:str, price:float, category:Category):

        if price <= 0:
            raise ValueError("Price must greater than zero")

        self.item_id = item_id,
        self.name = name,
        self.price = price,
        self.category = category
    
    def display_info(self):
        print(
            f"{self.item_id}.{self.name}"
            f"RS.{self.price:.2f}"
            f"({self.category.value})"
        )

    def __str__(self):
        return f"{self.name} -RS {self.price:.2f}"
    