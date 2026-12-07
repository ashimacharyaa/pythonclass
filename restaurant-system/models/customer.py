import re

class Customer:

    def __init__(
            self,
            customer_id: int,
            name: str,
            email: str,
            phone: str
    ):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")

        self._name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

        if not re.match(pattern, value):
            raise ValueError("Invalid email address")

        self._email = value

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Number must be 10 digit")

        self._phone = value

    def display_info(self):
        print(f"Customer ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone}")
