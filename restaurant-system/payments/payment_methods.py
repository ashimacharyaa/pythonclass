from payments.payment import Payment

class CashPayment(Payment):

    def process_payment(self, amount:float) -> bool:
        print(f"Processing cash payment: RS {amount:.2f}")
        print("Cash Payment Successful")

        return True

class EsewaPayment(Payment):

    def __init__(self, phone_number:str):
        self.phone_number = phone_number

    def process_payment(self, amount:float):
        print(
            f"PROCESSING PAYMENT through {self.phone_number}"
            f"Esewa {amount} amount, done payment successful"
        )

        return True

class CardPayment(Payment):

    def __init__(self, card_holder:str):
        self.card_holder = card_holder

    def process_payment(self, amount:float) -> bool:
        print("Payment of {amount} amount successful")
        print("Account holder name: {self.card_holder}")

        return True
    