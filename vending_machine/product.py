class Product:
    def __init__(self, name: str, price: float, quantity: int = 0):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def is_available(self) -> bool:
        return self.quantity > 0
    
    def decrease_quantity(self):
        if self.quantity > 0:
            self.quantity -= 1
    
    def increase_quantity(self, amount: int = 1):
        self.quantity += amount
    
    def __str__(self):
        return f"{self.name} - ${self.price:.2f} ({self.quantity} available)"
