from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateSafetyLeverStateInput(str, Enum):
    """The updated state of the safety lever."""

    DISENGAGED = "disengaged"
    ENGAGED = "engaged"

    __str__ = str.__str__


StatusUpdateSafetyLeverStateInputOrStr: TypeAlias = Annotated[
    StatusUpdateSafetyLeverStateInput | str, open_enum_validator(StatusUpdateSafetyLeverStateInput)
]
