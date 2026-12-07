from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_report_configuration_data_sources import (
    ExperimentReportConfigurationDataSources,
    ExperimentReportConfigurationDataSourcesDict,
)
from .experiment_report_configuration_outputs import (
    ExperimentReportConfigurationOutputs,
    ExperimentReportConfigurationOutputsDict,
)


class ExperimentReportConfiguration(SdkBaseModel):
    outputs: Optional[ExperimentReportConfigurationOutputs] = UNSET
    data_sources: Optional[ExperimentReportConfigurationDataSources] = Field(default=UNSET, alias="dataSources")
    pre_experiment_duration: Optional[str] = Field(default=UNSET, alias="preExperimentDuration")
    """The duration before the experiment start time for the data sources to include in the report."""

    post_experiment_duration: Optional[str] = Field(default=UNSET, alias="postExperimentDuration")
    """The duration after the experiment end time for the data sources to include in the report."""


class ExperimentReportConfigurationDict(TypedDict):
    outputs: NotRequired[ExperimentReportConfigurationOutputsDict]
    data_sources: NotRequired[ExperimentReportConfigurationDataSourcesDict]
    pre_experiment_duration: NotRequired[str]
    post_experiment_duration: NotRequired[str]
