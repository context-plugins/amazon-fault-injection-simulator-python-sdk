from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsFaultInjectionSimulatorSafetyLeversApi(str, Enum):
    """The state of the safety lever."""

    DISENGAGED = "disengaged"
    ENGAGED = "engaged"
    ENGAGING = "engaging"

    __str__ = str.__str__


StatusAwsFaultInjectionSimulatorSafetyLeversApiOrStr: TypeAlias = Annotated[
    StatusAwsFaultInjectionSimulatorSafetyLeversApi | str,
    open_enum_validator(StatusAwsFaultInjectionSimulatorSafetyLeversApi),
]
