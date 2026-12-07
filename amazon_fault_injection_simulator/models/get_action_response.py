from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict


class GetActionResponse(SdkBaseModel):
    action: Optional[Action] = UNSET


class GetActionResponseDict(TypedDict):
    action: NotRequired[ActionDict]
