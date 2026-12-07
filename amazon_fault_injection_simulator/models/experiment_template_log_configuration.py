from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_cloud_watch_logs_log_configuration import (
    ExperimentTemplateCloudWatchLogsLogConfiguration,
    ExperimentTemplateCloudWatchLogsLogConfigurationDict,
)
from .experiment_template_s3_log_configuration import (
    ExperimentTemplateS3LogConfiguration,
    ExperimentTemplateS3LogConfigurationDict,
)


class ExperimentTemplateLogConfiguration(SdkBaseModel):
    cloud_watch_logs_configuration: Optional[ExperimentTemplateCloudWatchLogsLogConfiguration] = Field(
        default=UNSET, alias="cloudWatchLogsConfiguration"
    )
    s3_configuration: Optional[ExperimentTemplateS3LogConfiguration] = Field(default=UNSET, alias="s3Configuration")
    log_schema_version: Optional[int] = Field(default=UNSET, alias="logSchemaVersion")
    """The schema version."""


class ExperimentTemplateLogConfigurationDict(TypedDict):
    cloud_watch_logs_configuration: NotRequired[ExperimentTemplateCloudWatchLogsLogConfigurationDict]
    s3_configuration: NotRequired[ExperimentTemplateS3LogConfigurationDict]
    log_schema_version: NotRequired[int]
