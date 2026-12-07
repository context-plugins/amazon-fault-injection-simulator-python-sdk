from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmptyTargetResolutionModeUpdateExperimentTemplateExperimentOptionsInput(str, Enum):
    """The empty target resolution mode of the experiment template."""

    FAIL = "fail"
    SKIP = "skip"

    __str__ = str.__str__


EmptyTargetResolutionModeUpdateExperimentTemplateExperimentOptionsInputOrStr: TypeAlias = Annotated[
    EmptyTargetResolutionModeUpdateExperimentTemplateExperimentOptionsInput | str,
    open_enum_validator(EmptyTargetResolutionModeUpdateExperimentTemplateExperimentOptionsInput),
]
