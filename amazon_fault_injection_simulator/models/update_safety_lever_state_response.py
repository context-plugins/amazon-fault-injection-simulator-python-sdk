from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .safety_lever import SafetyLever, SafetyLeverDict


class UpdateSafetyLeverStateResponse(SdkBaseModel):
    safety_lever: Optional[SafetyLever] = Field(default=UNSET, alias="safetyLever")


class UpdateSafetyLeverStateResponseDict(TypedDict):
    safety_lever: NotRequired[SafetyLeverDict]
