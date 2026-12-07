from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_experiment_report_state import StatusExperimentReportStateOrStr
from .experiment_report_error import ExperimentReportError, ExperimentReportErrorDict


class ExperimentReportState(SdkBaseModel):
    status: Optional[StatusExperimentReportStateOrStr] = UNSET
    """The state of the experiment report generation."""

    reason: Optional[str] = UNSET
    """The reason for the state of the experiment report generation."""

    error: Optional[ExperimentReportError] = UNSET


class ExperimentReportStateDict(TypedDict):
    status: NotRequired[StatusExperimentReportStateOrStr]
    reason: NotRequired[str]
    error: NotRequired[ExperimentReportErrorDict]
