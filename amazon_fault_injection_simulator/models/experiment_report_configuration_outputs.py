from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_report_configuration_outputs_s3_configuration import (
    ExperimentReportConfigurationOutputsS3Configuration,
    ExperimentReportConfigurationOutputsS3ConfigurationDict,
)


class ExperimentReportConfigurationOutputs(SdkBaseModel):
    s3_configuration: Optional[ExperimentReportConfigurationOutputsS3Configuration] = Field(
        default=UNSET, alias="s3Configuration"
    )


class ExperimentReportConfigurationOutputsDict(TypedDict):
    s3_configuration: NotRequired[ExperimentReportConfigurationOutputsS3ConfigurationDict]
