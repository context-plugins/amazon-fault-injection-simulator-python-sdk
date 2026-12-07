from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmptyTargetResolutionModeExperimentTemplateExperimentOptions(str, Enum):
    """The empty target resolution mode for an experiment template."""

    FAIL = "fail"
    SKIP = "skip"

    __str__ = str.__str__


EmptyTargetResolutionModeExperimentTemplateExperimentOptionsOrStr: TypeAlias = Annotated[
    EmptyTargetResolutionModeExperimentTemplateExperimentOptions | str,
    open_enum_validator(EmptyTargetResolutionModeExperimentTemplateExperimentOptions),
]
