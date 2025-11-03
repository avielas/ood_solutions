from abc import ABC, abstractmethod
from enum import Enum


class MachineState(Enum):
    IDLE = "IDLE"
    SELECTION = "SELECTION"
    PAYMENT = "PAYMENT"
    DISPENSING = "DISPENSING"


class State(ABC):
    @abstractmethod
    def select_product(self, machine, product_name: str):
        pass
    
    @abstractmethod
    def insert_money(self, machine, amount: float):
        pass
    
    @abstractmethod
    def dispense(self, machine):
        pass
    
    @abstractmethod
    def cancel(self, machine):
        pass


class IdleState(State):
    def select_product(self, machine, product_name: str):
        if machine.inventory.is_available(product_name):
            machine.selected_product = product_name
            machine.set_state(machine.selection_state)
            print(f"Selected: {product_name}")
        else:
            print(f"Product '{product_name}' not available")
    
    def insert_money(self, machine, amount: float):
        print("Please select a product first")
    
    def dispense(self, machine):
        print("Please select a product first")
    
    def cancel(self, machine):
        print("No transaction to cancel")


class SelectionState(State):
    def select_product(self, machine, product_name: str):
        print("Product already selected. Cancel to choose another")
    
    def insert_money(self, machine, amount: float):
        machine.cash_payment.insert_cash(amount)
        machine.set_state(machine.payment_state)
        print(f"Inserted: ${amount:.2f}")
    
    def dispense(self, machine):
        print("Please insert money first")
    
    def cancel(self, machine):
        machine.selected_product = None
        machine.set_state(machine.idle_state)
        print("Selection cancelled")


class PaymentState(State):
    def select_product(self, machine, product_name: str):
        print("Payment in progress. Cancel to select another product")
    
    def insert_money(self, machine, amount: float):
        machine.cash_payment.insert_cash(amount)
        print(f"Inserted: ${amount:.2f}")
    
    def dispense(self, machine):
        product = machine.inventory.get_product(machine.selected_product)
        if machine.cash_payment.process_payment(product.price):
            machine.set_state(machine.dispensing_state)
            machine.inventory.dispense_product(machine.selected_product)
            change = machine.cash_payment.get_change(product.price)
            print(f"Dispensing {machine.selected_product}")
            if change > 0:
                print(f"Change: ${change:.2f}")
            machine.selected_product = None
            machine.set_state(machine.idle_state)
        else:
            print(f"Insufficient funds. Need ${product.price:.2f}")
    
    def cancel(self, machine):
        returned = machine.cash_payment.return_cash()
        print(f"Transaction cancelled. Returned: ${returned:.2f}")
        machine.selected_product = None
        machine.set_state(machine.idle_state)


class DispensingState(State):
    def select_product(self, machine, product_name: str):
        print("Dispensing in progress")
    
    def insert_money(self, machine, amount: float):
        print("Dispensing in progress")
    
    def dispense(self, machine):
        print("Already dispensing")
    
    def cancel(self, machine):
        print("Cannot cancel while dispensing")
