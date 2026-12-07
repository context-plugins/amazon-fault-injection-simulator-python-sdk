from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_target_account_configuration import (
    ExperimentTargetAccountConfiguration,
    ExperimentTargetAccountConfigurationDict,
)


class GetExperimentTargetAccountConfigurationResponse(SdkBaseModel):
    target_account_configuration: Optional[ExperimentTargetAccountConfiguration] = Field(
        default=UNSET, alias="targetAccountConfiguration"
    )


class GetExperimentTargetAccountConfigurationResponseDict(TypedDict):
    target_account_configuration: NotRequired[ExperimentTargetAccountConfigurationDict]
