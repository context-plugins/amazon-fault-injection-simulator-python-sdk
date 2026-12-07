from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentReportConfigurationOutputsS3Configuration(SdkBaseModel):
    bucket_name: Optional[str] = Field(default=UNSET, alias="bucketName")
    """The name of the S3 bucket where the experiment report will be stored."""

    prefix: Optional[str] = UNSET
    """The prefix of the S3 bucket where the experiment report will be stored."""


class ExperimentReportConfigurationOutputsS3ConfigurationDict(TypedDict):
    bucket_name: NotRequired[str]
    prefix: NotRequired[str]
