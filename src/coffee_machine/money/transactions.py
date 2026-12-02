from dataclasses import dataclass
from decimal import Decimal

from ..style.color_transform import ColorTransform


@dataclass(slots=True, kw_only=True)
class TransactionHandler:
    money_received: Decimal
    item_cost: Decimal

    def execute(self) -> bool:
        """
        Returns true when the payment is accepted or false if insufficient.
        """
        if self.on_transaction_failure():
            transaction_failure_message()
            return False
        print()
        get_cash_collected(self.money_received)
        self.has_change()
        return True

    def has_change(self) -> None:
        if (change := self.calculate_change()) > 0:
            has_change_message(change)

    def calculate_change(self) -> Decimal:
        return Decimal(value=self.money_received - self.item_cost)

    def on_transaction_failure(self) -> bool:
        return self.money_received < self.item_cost


@ColorTransform.GREEN.print(endlines=2)
def get_cash_collected(change: Decimal) -> str:
    return f"Cash collected is ${change:.2f}"


@ColorTransform.GREEN.print(endlines=2)
def has_change_message(change: Decimal) -> str:
    return f"Your change is ${change:.2f}"


@ColorTransform.RED.print(endlines=2)
def transaction_failure_message() -> str:
    return "Sorry! That's not enough money. Money refunded."
