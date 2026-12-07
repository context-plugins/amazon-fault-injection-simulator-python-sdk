from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_cloud_watch_logs_log_configuration import (
    ExperimentCloudWatchLogsLogConfiguration,
    ExperimentCloudWatchLogsLogConfigurationDict,
)
from .experiment_s3_log_configuration import ExperimentS3LogConfiguration, ExperimentS3LogConfigurationDict


class ExperimentLogConfiguration(SdkBaseModel):
    cloud_watch_logs_configuration: Optional[ExperimentCloudWatchLogsLogConfiguration] = Field(
        default=UNSET, alias="cloudWatchLogsConfiguration"
    )
    s3_configuration: Optional[ExperimentS3LogConfiguration] = Field(default=UNSET, alias="s3Configuration")
    log_schema_version: Optional[int] = Field(default=UNSET, alias="logSchemaVersion")
    """The schema version."""


class ExperimentLogConfigurationDict(TypedDict):
    cloud_watch_logs_configuration: NotRequired[ExperimentCloudWatchLogsLogConfigurationDict]
    s3_configuration: NotRequired[ExperimentS3LogConfigurationDict]
    log_schema_version: NotRequired[int]
