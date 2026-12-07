from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentS3LogConfiguration(SdkBaseModel):
    bucket_name: Optional[str] = Field(default=UNSET, alias="bucketName")
    """The name of the destination bucket."""

    prefix: Optional[str] = UNSET
    """The bucket prefix."""


class ExperimentS3LogConfigurationDict(TypedDict):
    bucket_name: NotRequired[str]
    prefix: NotRequired[str]
