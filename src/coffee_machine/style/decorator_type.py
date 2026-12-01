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


def print_in_style(
    style: RichColors = RichColors.WHITE, endlines=1
) -> Callable:
    endlines: str = get_newlines(interval=endlines)
    return print_in_color(style=style, end=endlines)


def get_newlines(interval: int = 1) -> str:
    return "\n" * interval if interval > 0 else ""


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


class _DecoratorType(Enum):
    FIGLETIZE_TITLE = decorator.StyledFigletPrinter(
        font=FontType.SLANT, use_output=True, style=RichColors.YELLOW
    )
    PRINT_IN_YELLOW = print_in_style(style=RichColors.YELLOW, endlines=1)
    PRINT_IN_GREEN = print_in_style(style=RichColors.BOLD_GREEN, endlines=2)
    PRINT_IN_RED = print_in_style(style=RichColors.BOLD_RED, endlines=2)
    PRINT_IN_WHITE = print_in_style(style=RichColors.WHITE, endlines=2)
    COLORIZE_IN_GREEN = decorator.Colorizer(style=RichColors.BOLD_GREEN)
    INPUT_IN_YELLOW = input_in_color(style=RichColors.YELLOW)
    INPUT_IN_WHITE = input_in_color(style=RichColors.WHITE)
    PRINT_PADDED_YELLOW = padded_print(style=RichColors.YELLOW)
    PRINT_PADDED_RED = padded_print(style=RichColors.BOLD_RED)

    def __call__(
        self,
    ) -> (
        decorator.Colorizer
        | decorator.StyledFigletPrinter
        | decorator.StylizedIndentPrinter
    ):
        return self.value
