from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_fault_injection_simulator_safety_levers_api import (
    StatusAwsFaultInjectionSimulatorSafetyLeversApiOrStr,
)


class SafetyLeverState(SdkBaseModel):
    status: Optional[StatusAwsFaultInjectionSimulatorSafetyLeversApiOrStr] = UNSET
    """The state of the safety lever."""

    reason: Optional[str] = UNSET
    """The reason for the state of the safety lever."""


class SafetyLeverStateDict(TypedDict):
    status: NotRequired[StatusAwsFaultInjectionSimulatorSafetyLeversApiOrStr]
    reason: NotRequired[str]
