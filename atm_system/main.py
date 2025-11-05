from atm import ATM


def main():
    # Initialize ATM
    atm = ATM.get_instance()
    
    # Create accounts
    print("=== Setting up accounts ===")
    account1 = atm.bank.create_account("123456", "1234", "checking", 1000.0)
    account2 = atm.bank.create_account("789012", "5678", "savings", 500.0)
    print(f"Created checking account: {account1.account_number}")
    print(f"Created savings account: {account2.account_number}")
    
    # Simulate customer transaction
    print("\n=== Customer Transaction ===")
    print(atm.insert_card("123456"))
    print(atm.enter_pin("1234"))
    print(atm.check_balance())
    print(atm.withdraw(200.0))
    print(atm.check_balance())
    print(atm.deposit(50.0))
    print(atm.check_balance())
    print(atm.transfer(100.0, "789012"))
    print(atm.check_balance())
    print(atm.eject_card())
    
    # Verify transfer
    print("\n=== Verify Transfer ===")
    print(atm.insert_card("789012"))
    print(atm.enter_pin("5678"))
    print(atm.check_balance())
    print(atm.eject_card())
    
    # Test failed PIN
    print("\n=== Failed Authentication ===")
    print(atm.insert_card("123456"))
    print(atm.enter_pin("0000"))


if __name__ == "__main__":
    main()
