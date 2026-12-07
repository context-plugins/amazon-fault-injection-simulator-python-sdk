from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_targeting_experiment_template_experiment_options import (
    AccountTargetingExperimentTemplateExperimentOptionsOrStr,
)
from .enums.empty_target_resolution_mode_experiment_template_experiment_options import (
    EmptyTargetResolutionModeExperimentTemplateExperimentOptionsOrStr,
)


class ExperimentTemplateExperimentOptions(SdkBaseModel):
    account_targeting: Optional[AccountTargetingExperimentTemplateExperimentOptionsOrStr] = Field(
        default=UNSET, alias="accountTargeting"
    )
    """The account targeting setting for an experiment template."""

    empty_target_resolution_mode: Optional[EmptyTargetResolutionModeExperimentTemplateExperimentOptionsOrStr] = Field(
        default=UNSET, alias="emptyTargetResolutionMode"
    )
    """The empty target resolution mode for an experiment template."""


class ExperimentTemplateExperimentOptionsDict(TypedDict):
    account_targeting: NotRequired[AccountTargetingExperimentTemplateExperimentOptionsOrStr]
    empty_target_resolution_mode: NotRequired[EmptyTargetResolutionModeExperimentTemplateExperimentOptionsOrStr]
