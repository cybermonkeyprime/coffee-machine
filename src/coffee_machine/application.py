#!/usr/bin/env python
from collections.abc import Callable
from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum

from .cursor_ctrl import clear_screen
from .drinks import DRINK_CONFIG, DrinkType, drink_price
from .exception.decorator.abort_decorator import AbortDecorator
from .menu import get_drink_menu
from .orders import OrderDirector
from .prompt import get_prompt
from .resources import RESOURCES
from .style.color_transform import ColorTransform
from .versioning.version_config import SoftwareVersion


@dataclass(slots=True, kw_only=True)
class Status:
    is_on: bool
    profit: Decimal


class StrType(StrEnum):
    INVALID_OPTION = "Please select a valid option."
    REQUEST_ORDER = "What would you like? "
    # ({'/'.join(DRINK_CONFIG.keys())}): "

    def render(self) -> str:
        decorator_map: frozendict[StrType, Callable] = frozendict(
            {  # pyrefly: ignore [bad-argument-count]
                StrType.INVALID_OPTION: ColorTransform.RED.print(endlines=2),
                StrType.REQUEST_ORDER: ColorTransform.GREEN.colorize(),
            }
        )
        decorator: Callable | None = decorator_map.get(self)

        def val_func() -> str:
            return self.value

        return decorator(val_func)() if decorator else self.value


STATUS = Status(is_on=True, profit=Decimal(0.0))


@ColorTransform.YELLOW.print()
def get_report() -> str:
    RESOURCES.get_all_info()
    return f"Money: ${STATUS.profit:.2f}"


@ColorTransform.YELLOW.print()
def turn_off() -> str:
    STATUS.is_on = False
    return "Thank you!"


def process_drink_order(user_choice: str) -> None:
    order_director = OrderDirector(order=user_choice)
    order_director.process_order()
    STATUS.profit += order_director.profit


@AbortDecorator()
def coffee_machine() -> None:
    """Main function to run the coffee machine."""

    options: dict[str, Callable] = {
        "quit": turn_off,
        "report": get_report,
    }
    while STATUS.is_on:
        user_choice: str = get_prompt(
            message=StrType.REQUEST_ORDER.render(), target_type=str
        ).lower()
        if handler := options.get(user_choice):
            handler()
            continue

        if user_choice not in DRINK_CONFIG:
            StrType.INVALID_OPTION.render()

        if user_choice in DRINK_CONFIG:
            drink_price(DrinkType[user_choice.upper()])
            process_drink_order(user_choice)
        # clear_screen()


APPLICATION_STEPS: tuple[Callable, ...] = (
    clear_screen,
    SoftwareVersion.header,
    get_drink_menu,
    coffee_machine,
)


def run() -> None:
    for step in APPLICATION_STEPS:
        if callable(step):
            step()


if __name__ == "__main__":
    run()
