from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionsModeStartExperimentExperimentOptionsInput(str, Enum):
    """Specifies the actions mode for experiment options."""

    SKIP_ALL = "skip-all"
    RUN_ALL = "run-all"

    __str__ = str.__str__


ActionsModeStartExperimentExperimentOptionsInputOrStr: TypeAlias = Annotated[
    ActionsModeStartExperimentExperimentOptionsInput | str,
    open_enum_validator(ActionsModeStartExperimentExperimentOptionsInput),
]
