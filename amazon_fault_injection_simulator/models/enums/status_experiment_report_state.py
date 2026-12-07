from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExperimentReportState(str, Enum):
    """The state of the experiment report generation."""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    FAILED = "failed"

    __str__ = str.__str__


StatusExperimentReportStateOrStr: TypeAlias = Annotated[
    StatusExperimentReportState | str, open_enum_validator(StatusExperimentReportState)
]
