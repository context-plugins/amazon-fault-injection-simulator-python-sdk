from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_targeting_aws_fault_injection_simulator_experiments_api import (
    AccountTargetingAwsFaultInjectionSimulatorExperimentsApiOrStr,
)
from .enums.actions_mode import ActionsModeOrStr
from .enums.empty_target_resolution_mode_aws_fault_injection_simulator_experiments_api import (
    EmptyTargetResolutionModeAwsFaultInjectionSimulatorExperimentsApiOrStr,
)


class ExperimentOptions(SdkBaseModel):
    account_targeting: Optional[AccountTargetingAwsFaultInjectionSimulatorExperimentsApiOrStr] = Field(
        default=UNSET, alias="accountTargeting"
    )
    """The account targeting setting for an experiment."""

    empty_target_resolution_mode: Optional[
        EmptyTargetResolutionModeAwsFaultInjectionSimulatorExperimentsApiOrStr
    ] = Field(default=UNSET, alias="emptyTargetResolutionMode")
    """The empty target resolution mode for an experiment."""

    actions_mode: Optional[ActionsModeOrStr] = Field(default=UNSET, alias="actionsMode")
    """The actions mode of the experiment that is set from the StartExperiment API command."""


class ExperimentOptionsDict(TypedDict):
    account_targeting: NotRequired[AccountTargetingAwsFaultInjectionSimulatorExperimentsApiOrStr]
    empty_target_resolution_mode: NotRequired[EmptyTargetResolutionModeAwsFaultInjectionSimulatorExperimentsApiOrStr]
    actions_mode: NotRequired[ActionsModeOrStr]
