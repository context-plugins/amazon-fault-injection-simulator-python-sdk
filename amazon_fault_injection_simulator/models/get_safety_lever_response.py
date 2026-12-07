from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .safety_lever import SafetyLever, SafetyLeverDict


class GetSafetyLeverResponse(SdkBaseModel):
    safety_lever: Optional[SafetyLever] = Field(default=UNSET, alias="safetyLever")


class GetSafetyLeverResponseDict(TypedDict):
    safety_lever: NotRequired[SafetyLeverDict]
