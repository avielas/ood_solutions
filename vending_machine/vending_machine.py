from inventory import Inventory
from payment import CashPayment
from state import IdleState, SelectionState, PaymentState, DispensingState


class VendingMachine:
    _instance = None
    
    @staticmethod
    def get_instance():
        if VendingMachine._instance is None:
            VendingMachine._instance = VendingMachine()
        return VendingMachine._instance
    
    def __init__(self):
        if VendingMachine._instance is not None:
            raise Exception("Use get_instance() method")
        
        self.inventory = Inventory()
        self.cash_payment = CashPayment()
        self.selected_product = None
        
        # Initialize states
        self.idle_state = IdleState()
        self.selection_state = SelectionState()
        self.payment_state = PaymentState()
        self.dispensing_state = DispensingState()
        
        self.current_state = self.idle_state
    
    def set_state(self, state):
        self.current_state = state
    
    def add_product(self, name: str, price: float, quantity: int):
        self.inventory.add_product(name, price, quantity)
    
    def select_product(self, product_name: str):
        self.current_state.select_product(self, product_name)
    
    def insert_cash(self, amount: float):
        self.current_state.insert_money(self, amount)
    
    def dispense(self):
        self.current_state.dispense(self)
    
    def cancel(self):
        self.current_state.cancel(self)
    
    def display_products(self):
        print("\n=== Available Products ===")
        for product in self.inventory.list_products():
            print(product)
        print()
