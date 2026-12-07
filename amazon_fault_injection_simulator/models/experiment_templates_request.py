from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_experiment_template_action_input import (
    CreateExperimentTemplateActionInput,
    CreateExperimentTemplateActionInputDict,
)
from .create_experiment_template_experiment_options_input import (
    CreateExperimentTemplateExperimentOptionsInput,
    CreateExperimentTemplateExperimentOptionsInputDict,
)
from .create_experiment_template_log_configuration_input import (
    CreateExperimentTemplateLogConfigurationInput,
    CreateExperimentTemplateLogConfigurationInputDict,
)
from .create_experiment_template_report_configuration_input import (
    CreateExperimentTemplateReportConfigurationInput,
    CreateExperimentTemplateReportConfigurationInputDict,
)
from .create_experiment_template_stop_condition_input import (
    CreateExperimentTemplateStopConditionInput,
    CreateExperimentTemplateStopConditionInputDict,
)
from .create_experiment_template_target_input import (
    CreateExperimentTemplateTargetInput,
    CreateExperimentTemplateTargetInputDict,
)


class ExperimentTemplatesRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    description: str
    """A description for the experiment template."""

    stop_conditions: list[CreateExperimentTemplateStopConditionInput] = Field(alias="stopConditions")
    """The stop conditions."""

    targets: Optional[dict[str, CreateExperimentTemplateTargetInput]] = UNSET
    """The targets for the experiment."""

    actions: dict[str, CreateExperimentTemplateActionInput]
    """The actions for the experiment."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM role that grants the FIS service permission to perform service actions
    on your behalf."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the experiment template."""

    log_configuration: Optional[CreateExperimentTemplateLogConfigurationInput] = Field(
        default=UNSET, alias="logConfiguration"
    )
    experiment_options: Optional[CreateExperimentTemplateExperimentOptionsInput] = Field(
        default=UNSET, alias="experimentOptions"
    )
    experiment_report_configuration: Optional[CreateExperimentTemplateReportConfigurationInput] = Field(
        default=UNSET, alias="experimentReportConfiguration"
    )


class ExperimentTemplatesRequestDict(TypedDict):
    client_token: str
    description: str
    stop_conditions: list[CreateExperimentTemplateStopConditionInputDict]
    targets: NotRequired[dict[str, CreateExperimentTemplateTargetInputDict]]
    actions: dict[str, CreateExperimentTemplateActionInputDict]
    role_arn: str
    tags: NotRequired[dict[str, str]]
    log_configuration: NotRequired[CreateExperimentTemplateLogConfigurationInputDict]
    experiment_options: NotRequired[CreateExperimentTemplateExperimentOptionsInputDict]
    experiment_report_configuration: NotRequired[CreateExperimentTemplateReportConfigurationInputDict]
