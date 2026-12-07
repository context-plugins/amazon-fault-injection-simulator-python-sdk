from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_target_account_configuration_summary import (
    ExperimentTargetAccountConfigurationSummary,
    ExperimentTargetAccountConfigurationSummaryDict,
)


class ListExperimentTargetAccountConfigurationsResponse(SdkBaseModel):
    target_account_configurations: Optional[list[ExperimentTargetAccountConfigurationSummary]] = Field(
        default=UNSET, alias="targetAccountConfigurations"
    )
    """The target account configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListExperimentTargetAccountConfigurationsResponseDict(TypedDict):
    target_account_configurations: NotRequired[list[ExperimentTargetAccountConfigurationSummaryDict]]
    next_token: NotRequired[str]
