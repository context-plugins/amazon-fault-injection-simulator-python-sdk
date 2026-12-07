from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExperimentTemplateCloudWatchLogsLogConfigurationInput(SdkBaseModel):
    log_group_arn: str = Field(alias="logGroupArn")
    """The Amazon Resource Name (ARN) of the destination Amazon CloudWatch Logs log group."""


class ExperimentTemplateCloudWatchLogsLogConfigurationInputDict(TypedDict):
    log_group_arn: str
