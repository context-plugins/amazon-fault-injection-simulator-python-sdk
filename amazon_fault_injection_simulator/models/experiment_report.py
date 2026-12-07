from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_report_s3_report import ExperimentReportS3Report, ExperimentReportS3ReportDict
from .experiment_report_state import ExperimentReportState, ExperimentReportStateDict


class ExperimentReport(SdkBaseModel):
    state: Optional[ExperimentReportState] = UNSET
    s3_reports: Optional[list[ExperimentReportS3Report]] = Field(default=UNSET, alias="s3Reports")
    """The S3 destination of the experiment report."""


class ExperimentReportDict(TypedDict):
    state: NotRequired[ExperimentReportStateDict]
    s3_reports: NotRequired[list[ExperimentReportS3ReportDict]]
