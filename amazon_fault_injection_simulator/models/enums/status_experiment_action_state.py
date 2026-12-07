from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExperimentActionState(str, Enum):
    """The state of the action."""

    PENDING = "pending"
    INITIATING = "initiating"
    RUNNING = "running"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    STOPPING = "stopping"
    STOPPED = "stopped"
    FAILED = "failed"
    SKIPPED = "skipped"

    __str__ = str.__str__


StatusExperimentActionStateOrStr: TypeAlias = Annotated[
    StatusExperimentActionState | str, open_enum_validator(StatusExperimentActionState)
]
