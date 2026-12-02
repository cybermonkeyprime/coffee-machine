from enum import Enum

from ..style.color_transform import ColorTransform


class SoftwareVersion(Enum):
    """Enumeration for software version constants."""

    TITLE = "JavaGenie"

    @classmethod
    def to_dict(cls) -> dict:
        return {
            name.lower(): member.value
            for name, member in cls.__members__.items()
        }

    @classmethod
    @ColorTransform.YELLOW.figletize()
    def header(cls) -> str:
        return cls.TITLE.value
