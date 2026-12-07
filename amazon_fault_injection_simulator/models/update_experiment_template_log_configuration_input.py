from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_cloud_watch_logs_log_configuration_input import (
    ExperimentTemplateCloudWatchLogsLogConfigurationInput,
    ExperimentTemplateCloudWatchLogsLogConfigurationInputDict,
)
from .experiment_template_s3_log_configuration_input import (
    ExperimentTemplateS3LogConfigurationInput,
    ExperimentTemplateS3LogConfigurationInputDict,
)


class UpdateExperimentTemplateLogConfigurationInput(SdkBaseModel):
    cloud_watch_logs_configuration: Optional[ExperimentTemplateCloudWatchLogsLogConfigurationInput] = Field(
        default=UNSET, alias="cloudWatchLogsConfiguration"
    )
    s3_configuration: Optional[ExperimentTemplateS3LogConfigurationInput] = Field(
        default=UNSET, alias="s3Configuration"
    )
    log_schema_version: Optional[int] = Field(default=UNSET, alias="logSchemaVersion")
    """The schema version."""


class UpdateExperimentTemplateLogConfigurationInputDict(TypedDict):
    cloud_watch_logs_configuration: NotRequired[ExperimentTemplateCloudWatchLogsLogConfigurationInputDict]
    s3_configuration: NotRequired[ExperimentTemplateS3LogConfigurationInputDict]
    log_schema_version: NotRequired[int]
