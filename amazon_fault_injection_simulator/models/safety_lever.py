from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .safety_lever_state import SafetyLeverState, SafetyLeverStateDict


class SafetyLever(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the safety lever."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the safety lever."""

    state: Optional[SafetyLeverState] = UNSET


class SafetyLeverDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    state: NotRequired[SafetyLeverStateDict]
