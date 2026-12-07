from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_report_configuration_data_sources_input import (
    ExperimentTemplateReportConfigurationDataSourcesInput,
    ExperimentTemplateReportConfigurationDataSourcesInputDict,
)
from .experiment_template_report_configuration_outputs_input import (
    ExperimentTemplateReportConfigurationOutputsInput,
    ExperimentTemplateReportConfigurationOutputsInputDict,
)


class CreateExperimentTemplateReportConfigurationInput(SdkBaseModel):
    outputs: Optional[ExperimentTemplateReportConfigurationOutputsInput] = UNSET
    data_sources: Optional[ExperimentTemplateReportConfigurationDataSourcesInput] = Field(
        default=UNSET, alias="dataSources"
    )
    pre_experiment_duration: Optional[str] = Field(default=UNSET, alias="preExperimentDuration")
    """The duration before the experiment start time for the data sources to include in the report."""

    post_experiment_duration: Optional[str] = Field(default=UNSET, alias="postExperimentDuration")
    """The duration after the experiment end time for the data sources to include in the report."""


class CreateExperimentTemplateReportConfigurationInputDict(TypedDict):
    outputs: NotRequired[ExperimentTemplateReportConfigurationOutputsInputDict]
    data_sources: NotRequired[ExperimentTemplateReportConfigurationDataSourcesInputDict]
    pre_experiment_duration: NotRequired[str]
    post_experiment_duration: NotRequired[str]
