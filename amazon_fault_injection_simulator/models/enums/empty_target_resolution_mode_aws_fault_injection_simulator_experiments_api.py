from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmptyTargetResolutionModeAwsFaultInjectionSimulatorExperimentsApi(str, Enum):
    """The empty target resolution mode for an experiment."""

    FAIL = "fail"
    SKIP = "skip"

    __str__ = str.__str__


EmptyTargetResolutionModeAwsFaultInjectionSimulatorExperimentsApiOrStr: TypeAlias = Annotated[
    EmptyTargetResolutionModeAwsFaultInjectionSimulatorExperimentsApi | str,
    open_enum_validator(EmptyTargetResolutionModeAwsFaultInjectionSimulatorExperimentsApi),
]
