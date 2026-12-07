from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_update_safety_lever_state_input import StatusUpdateSafetyLeverStateInputOrStr


class UpdateSafetyLeverStateInput(SdkBaseModel):
    status: StatusUpdateSafetyLeverStateInputOrStr
    """The updated state of the safety lever."""

    reason: str
    """The reason for updating the state of the safety lever."""


class UpdateSafetyLeverStateInputDict(TypedDict):
    status: StatusUpdateSafetyLeverStateInputOrStr
    reason: str
