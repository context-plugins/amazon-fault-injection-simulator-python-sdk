from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentTemplateS3LogConfigurationInput(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the destination bucket."""

    prefix: Optional[str] = UNSET
    """The bucket prefix."""


class ExperimentTemplateS3LogConfigurationInputDict(TypedDict):
    bucket_name: str
    prefix: NotRequired[str]
