from vending_machine import VendingMachine


def main():
    # Get vending machine instance
    vm = VendingMachine.get_instance()
    
    # Stock the machine
    vm.add_product("Coke", 1.50, 10)
    vm.add_product("Pepsi", 1.50, 8)
    vm.add_product("Chips", 2.00, 5)
    vm.add_product("Candy", 1.00, 15)
    vm.add_product("Water", 1.25, 12)
    
    # Display available products
    vm.display_products()
    
    # Scenario 1: Successful purchase with exact change
    print("--- Scenario 1: Exact Change ---")
    vm.select_product("Coke")
    vm.insert_cash(1.50)
    vm.dispense()
    print()
    
    # Scenario 2: Purchase with change
    print("--- Scenario 2: With Change ---")
    vm.select_product("Candy")
    vm.insert_cash(2.00)
    vm.dispense()
    print()
    
    # Scenario 3: Insufficient funds
    print("--- Scenario 3: Insufficient Funds ---")
    vm.select_product("Chips")
    vm.insert_cash(1.00)
    vm.dispense()
    vm.insert_cash(1.00)
    vm.dispense()
    print()
    
    # Scenario 4: Cancel transaction
    print("--- Scenario 4: Cancel Transaction ---")
    vm.select_product("Water")
    vm.insert_cash(5.00)
    vm.cancel()
    print()
    
    # Scenario 5: Out of stock
    print("--- Scenario 5: Out of Stock ---")
    vm.select_product("Juice")
    print()
    
    # Display updated inventory
    vm.display_products()


if __name__ == "__main__":
    main()
