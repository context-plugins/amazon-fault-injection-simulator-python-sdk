from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .experiment_template_action import ExperimentTemplateAction, ExperimentTemplateActionDict
from .experiment_template_experiment_options import (
    ExperimentTemplateExperimentOptions,
    ExperimentTemplateExperimentOptionsDict,
)
from .experiment_template_log_configuration import (
    ExperimentTemplateLogConfiguration,
    ExperimentTemplateLogConfigurationDict,
)
from .experiment_template_report_configuration import (
    ExperimentTemplateReportConfiguration,
    ExperimentTemplateReportConfigurationDict,
)
from .experiment_template_stop_condition import ExperimentTemplateStopCondition, ExperimentTemplateStopConditionDict
from .experiment_template_target import ExperimentTemplateTarget, ExperimentTemplateTargetDict


class ExperimentTemplate(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the experiment template."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the experiment template."""

    description: Optional[str] = UNSET
    """The description for the experiment template."""

    targets: Optional[dict[str, ExperimentTemplateTarget]] = UNSET
    """The targets for the experiment."""

    actions: Optional[dict[str, ExperimentTemplateAction]] = UNSET
    """The actions for the experiment."""

    stop_conditions: Optional[list[ExperimentTemplateStopCondition]] = Field(default=UNSET, alias="stopConditions")
    """The stop conditions for the experiment."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time the experiment template was created."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdateTime")
    """The time the experiment template was last updated."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM role."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags for the experiment template."""

    log_configuration: Optional[ExperimentTemplateLogConfiguration] = Field(default=UNSET, alias="logConfiguration")
    experiment_options: Optional[ExperimentTemplateExperimentOptions] = Field(default=UNSET, alias="experimentOptions")
    target_account_configurations_count: Optional[int] = Field(default=UNSET, alias="targetAccountConfigurationsCount")
    """The count of target account configurations for the experiment template."""

    experiment_report_configuration: Optional[ExperimentTemplateReportConfiguration] = Field(
        default=UNSET, alias="experimentReportConfiguration"
    )


class ExperimentTemplateDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    targets: NotRequired[dict[str, ExperimentTemplateTargetDict]]
    actions: NotRequired[dict[str, ExperimentTemplateActionDict]]
    stop_conditions: NotRequired[list[ExperimentTemplateStopConditionDict]]
    creation_time: NotRequired[RFC3339DateTime]
    last_update_time: NotRequired[RFC3339DateTime]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    log_configuration: NotRequired[ExperimentTemplateLogConfigurationDict]
    experiment_options: NotRequired[ExperimentTemplateExperimentOptionsDict]
    target_account_configurations_count: NotRequired[int]
    experiment_report_configuration: NotRequired[ExperimentTemplateReportConfigurationDict]
