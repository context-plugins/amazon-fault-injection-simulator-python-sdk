from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmptyTargetResolutionMode(str, Enum):
    """Specifies the empty target resolution mode for experiment options."""

    FAIL = "fail"
    SKIP = "skip"

    __str__ = str.__str__


EmptyTargetResolutionModeOrStr: TypeAlias = Annotated[
    EmptyTargetResolutionMode | str, open_enum_validator(EmptyTargetResolutionMode)
]
