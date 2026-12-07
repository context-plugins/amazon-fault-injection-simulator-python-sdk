from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionsMode(str, Enum):
    """The actions mode of the experiment that is set from the StartExperiment API command."""

    SKIP_ALL = "skip-all"
    RUN_ALL = "run-all"

    __str__ = str.__str__


ActionsModeOrStr: TypeAlias = Annotated[ActionsMode | str, open_enum_validator(ActionsMode)]
