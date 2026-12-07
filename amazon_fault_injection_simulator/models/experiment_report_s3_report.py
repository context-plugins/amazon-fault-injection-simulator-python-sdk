from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentReportS3Report(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the generated report."""

    report_type: Optional[str] = Field(default=UNSET, alias="reportType")
    """The report type for the experiment report."""


class ExperimentReportS3ReportDict(TypedDict):
    arn: NotRequired[str]
    report_type: NotRequired[str]
