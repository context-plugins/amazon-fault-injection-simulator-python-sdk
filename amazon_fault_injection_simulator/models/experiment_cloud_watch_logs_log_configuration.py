from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentCloudWatchLogsLogConfiguration(SdkBaseModel):
    log_group_arn: Optional[str] = Field(default=UNSET, alias="logGroupArn")
    """The Amazon Resource Name (ARN) of the destination Amazon CloudWatch Logs log group."""


class ExperimentCloudWatchLogsLogConfigurationDict(TypedDict):
    log_group_arn: NotRequired[str]
