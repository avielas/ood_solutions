from typing import Dict, Optional


class CashDispenser:
    def __init__(self):
        self.denominations: Dict[int, int] = {
            100: 10,
            50: 20,
            20: 50,
            10: 50,
            5: 100
        }

    def has_cash(self, amount: float) -> bool:
        return self._can_dispense(int(amount))

    def dispense_cash(self, amount: float) -> Optional[Dict[int, int]]:
        amount = int(amount)
        if not self._can_dispense(amount):
            return None
        
        result = {}
        remaining = amount
        
        for denom in sorted(self.denominations.keys(), reverse=True):
            if remaining >= denom and self.denominations[denom] > 0:
                count = min(remaining // denom, self.denominations[denom])
                if count > 0:
                    result[denom] = count
                    self.denominations[denom] -= count
                    remaining -= denom * count
        
        if remaining == 0:
            return result
        
        # Rollback if couldn't dispense exact amount
        for denom, count in result.items():
            self.denominations[denom] += count
        return None

    def _can_dispense(self, amount: int) -> bool:
        remaining = amount
        temp_denoms = self.denominations.copy()
        
        for denom in sorted(temp_denoms.keys(), reverse=True):
            if remaining >= denom and temp_denoms[denom] > 0:
                count = min(remaining // denom, temp_denoms[denom])
                remaining -= denom * count
        
        return remaining == 0

    def add_cash(self, denomination: int, count: int):
        if denomination in self.denominations:
            self.denominations[denomination] += count

    def get_total_cash(self) -> float:
        return sum(denom * count for denom, count in self.denominations.items())
