from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .experiment_action import ExperimentAction, ExperimentActionDict
from .experiment_log_configuration import ExperimentLogConfiguration, ExperimentLogConfigurationDict
from .experiment_options import ExperimentOptions, ExperimentOptionsDict
from .experiment_report import ExperimentReport, ExperimentReportDict
from .experiment_report_configuration import ExperimentReportConfiguration, ExperimentReportConfigurationDict
from .experiment_state import ExperimentState, ExperimentStateDict
from .experiment_stop_condition import ExperimentStopCondition, ExperimentStopConditionDict
from .experiment_target import ExperimentTarget, ExperimentTargetDict


class Experiment(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the experiment."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the experiment."""

    experiment_template_id: Optional[str] = Field(default=UNSET, alias="experimentTemplateId")
    """The ID of the experiment template."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM role that grants the FIS service permission to perform service actions
    on your behalf."""

    state: Optional[ExperimentState] = UNSET
    targets: Optional[dict[str, ExperimentTarget]] = UNSET
    """The targets for the experiment."""

    actions: Optional[dict[str, ExperimentAction]] = UNSET
    """The actions for the experiment."""

    stop_conditions: Optional[list[ExperimentStopCondition]] = Field(default=UNSET, alias="stopConditions")
    """The stop conditions for the experiment."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time that the experiment was created."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time that the experiment started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time that the experiment ended."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags for the experiment."""

    log_configuration: Optional[ExperimentLogConfiguration] = Field(default=UNSET, alias="logConfiguration")
    experiment_options: Optional[ExperimentOptions] = Field(default=UNSET, alias="experimentOptions")
    target_account_configurations_count: Optional[int] = Field(default=UNSET, alias="targetAccountConfigurationsCount")
    """The count of target account configurations for the experiment."""

    experiment_report_configuration: Optional[ExperimentReportConfiguration] = Field(
        default=UNSET, alias="experimentReportConfiguration"
    )
    experiment_report: Optional[ExperimentReport] = Field(default=UNSET, alias="experimentReport")


class ExperimentDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    experiment_template_id: NotRequired[str]
    role_arn: NotRequired[str]
    state: NotRequired[ExperimentStateDict]
    targets: NotRequired[dict[str, ExperimentTargetDict]]
    actions: NotRequired[dict[str, ExperimentActionDict]]
    stop_conditions: NotRequired[list[ExperimentStopConditionDict]]
    creation_time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    log_configuration: NotRequired[ExperimentLogConfigurationDict]
    experiment_options: NotRequired[ExperimentOptionsDict]
    target_account_configurations_count: NotRequired[int]
    experiment_report_configuration: NotRequired[ExperimentReportConfigurationDict]
    experiment_report: NotRequired[ExperimentReportDict]
