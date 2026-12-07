from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_targeting import AccountTargetingOrStr
from .enums.empty_target_resolution_mode import EmptyTargetResolutionModeOrStr


class CreateExperimentTemplateExperimentOptionsInput(SdkBaseModel):
    account_targeting: Optional[AccountTargetingOrStr] = Field(default=UNSET, alias="accountTargeting")
    """Specifies the account targeting setting for experiment options."""

    empty_target_resolution_mode: Optional[EmptyTargetResolutionModeOrStr] = Field(
        default=UNSET, alias="emptyTargetResolutionMode"
    )
    """Specifies the empty target resolution mode for experiment options."""


class CreateExperimentTemplateExperimentOptionsInputDict(TypedDict):
    account_targeting: NotRequired[AccountTargetingOrStr]
    empty_target_resolution_mode: NotRequired[EmptyTargetResolutionModeOrStr]
