from collections.abc import Callable
from enum import Enum
from functools import partial

from . import decorator
from .decorator.figletizer import FontType
from .rich_colors import RichColors

print_in_color: partial[Callable] = partial(
    decorator.StylizedIndentPrinter, indent=1, use_output=True
)

input_in_color: partial[Callable] = partial(
    decorator.StylizedIndentPrinter, indent=2, use_output=False
)
padded_print: partial[Callable] = partial(print_in_color, begin="", end="\n\n")


class ColorType(Enum):
    RED = RichColors.BOLD_RED
    YELLOW = RichColors.YELLOW
    GREEN = RichColors.BOLD_GREEN
    WHITE = RichColors.WHITE

    def print(self, endlines=1) -> Callable:
        endlines: str = get_newlines(interval=endlines)
        return print_in_color(style=self.value, end=endlines)

    def input(self) -> Callable:
        return input_in_color(style=self.value)

    def colorize(self) -> decorator.Colorizer:
        return decorator.Colorizer(style=self.value)

    def figletize(self):
        return decorator.StyledFigletPrinter(
            font=FontType.SLANT, use_output=True, style=self.value
        )


def get_newlines(interval: int = 1) -> str:
    return "\n" * interval if interval > 0 else ""
