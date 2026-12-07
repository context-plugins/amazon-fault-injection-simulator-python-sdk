from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_safety_lever_state_input import UpdateSafetyLeverStateInput, UpdateSafetyLeverStateInputDict


class SafetyLeversStateRequest(SdkBaseModel):
    state: UpdateSafetyLeverStateInput


class SafetyLeversStateRequestDict(TypedDict):
    state: UpdateSafetyLeverStateInputDict
