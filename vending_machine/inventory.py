from typing import Dict, Optional
from product import Product


class Inventory:
    def __init__(self):
        self.products: Dict[str, Product] = {}
    
    def add_product(self, name: str, price: float, quantity: int):
        if name in self.products:
            self.products[name].increase_quantity(quantity)
        else:
            self.products[name] = Product(name, price, quantity)
    
    def get_product(self, name: str) -> Optional[Product]:
        return self.products.get(name)
    
    def is_available(self, name: str) -> bool:
        product = self.get_product(name)
        return product is not None and product.is_available()
    
    def dispense_product(self, name: str) -> bool:
        if self.is_available(name):
            self.products[name].decrease_quantity()
            return True
        return False
    
    def list_products(self):
        return [str(product) for product in self.products.values()]
