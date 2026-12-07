from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_configuration_s3_output import ReportConfigurationS3Output, ReportConfigurationS3OutputDict


class ExperimentTemplateReportConfigurationOutputs(SdkBaseModel):
    s3_configuration: Optional[ReportConfigurationS3Output] = Field(default=UNSET, alias="s3Configuration")


class ExperimentTemplateReportConfigurationOutputsDict(TypedDict):
    s3_configuration: NotRequired[ReportConfigurationS3OutputDict]
