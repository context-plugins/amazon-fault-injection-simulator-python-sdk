from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_configuration_s3_output_input import ReportConfigurationS3OutputInput, ReportConfigurationS3OutputInputDict


class ExperimentTemplateReportConfigurationOutputsInput(SdkBaseModel):
    s3_configuration: Optional[ReportConfigurationS3OutputInput] = Field(default=UNSET, alias="s3Configuration")


class ExperimentTemplateReportConfigurationOutputsInputDict(TypedDict):
    s3_configuration: NotRequired[ReportConfigurationS3OutputInputDict]
