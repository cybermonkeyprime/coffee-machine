from collections.abc import Callable
from enum import Enum
from functools import partial

from . import decorator
from .figlet_style import FigletStyle
from .rich_colors import RichColors

print_in_color: partial[Callable] = partial(
    decorator.StylizedIndentPrinter, indent=1, use_output=True
)

input_in_color: partial[Callable] = partial(
    decorator.StylizedIndentPrinter, indent=2, use_output=False
)


class ColorTransform(Enum):
    RED = RichColors.BOLD_RED
    YELLOW = RichColors.YELLOW
    GREEN = RichColors.BOLD_GREEN
    WHITE = RichColors.WHITE

    def print(self, endlines=1) -> Callable:
        ending: str = calculate_newlines(interval=endlines)
        return print_in_color(style=self.value, end=ending)

    def input(self) -> Callable:
        return input_in_color(style=self.value)

    def colorize(self) -> decorator.Colorizer:
        return decorator.Colorizer(style=self.value)

    def figletize(self) -> decorator.StyledFigletPrinter:
        return decorator.StyledFigletPrinter(
            font=FigletStyle.SLANT, use_output=True, style=self.value
        )


def calculate_newlines(interval: int = 1) -> str:
    return "\n" * interval if interval > 0 else ""
