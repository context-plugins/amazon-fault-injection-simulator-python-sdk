from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_experiment_template_action_input_item import (
    UpdateExperimentTemplateActionInputItem,
    UpdateExperimentTemplateActionInputItemDict,
)
from .update_experiment_template_experiment_options_input import (
    UpdateExperimentTemplateExperimentOptionsInput,
    UpdateExperimentTemplateExperimentOptionsInputDict,
)
from .update_experiment_template_log_configuration_input import (
    UpdateExperimentTemplateLogConfigurationInput,
    UpdateExperimentTemplateLogConfigurationInputDict,
)
from .update_experiment_template_report_configuration_input import (
    UpdateExperimentTemplateReportConfigurationInput,
    UpdateExperimentTemplateReportConfigurationInputDict,
)
from .update_experiment_template_stop_condition_input import (
    UpdateExperimentTemplateStopConditionInput,
    UpdateExperimentTemplateStopConditionInputDict,
)
from .update_experiment_template_target_input import (
    UpdateExperimentTemplateTargetInput,
    UpdateExperimentTemplateTargetInputDict,
)


class ExperimentTemplatesRequestUpdateExperimentTemplate(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description for the template."""

    stop_conditions: Optional[list[UpdateExperimentTemplateStopConditionInput]] = Field(
        default=UNSET, alias="stopConditions"
    )
    """The stop conditions for the experiment."""

    targets: Optional[dict[str, UpdateExperimentTemplateTargetInput]] = UNSET
    """The targets for the experiment."""

    actions: Optional[dict[str, UpdateExperimentTemplateActionInputItem]] = UNSET
    """The actions for the experiment."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM role that grants the FIS service permission to perform service actions
    on your behalf."""

    log_configuration: Optional[UpdateExperimentTemplateLogConfigurationInput] = Field(
        default=UNSET, alias="logConfiguration"
    )
    experiment_options: Optional[UpdateExperimentTemplateExperimentOptionsInput] = Field(
        default=UNSET, alias="experimentOptions"
    )
    experiment_report_configuration: Optional[UpdateExperimentTemplateReportConfigurationInput] = Field(
        default=UNSET, alias="experimentReportConfiguration"
    )


class ExperimentTemplatesRequestUpdateExperimentTemplateDict(TypedDict):
    description: NotRequired[str]
    stop_conditions: NotRequired[list[UpdateExperimentTemplateStopConditionInputDict]]
    targets: NotRequired[dict[str, UpdateExperimentTemplateTargetInputDict]]
    actions: NotRequired[dict[str, UpdateExperimentTemplateActionInputItemDict]]
    role_arn: NotRequired[str]
    log_configuration: NotRequired[UpdateExperimentTemplateLogConfigurationInputDict]
    experiment_options: NotRequired[UpdateExperimentTemplateExperimentOptionsInputDict]
    experiment_report_configuration: NotRequired[UpdateExperimentTemplateReportConfigurationInputDict]
