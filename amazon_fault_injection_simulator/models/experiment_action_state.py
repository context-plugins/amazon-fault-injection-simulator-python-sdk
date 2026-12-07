from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_experiment_action_state import StatusExperimentActionStateOrStr


class ExperimentActionState(SdkBaseModel):
    status: Optional[StatusExperimentActionStateOrStr] = UNSET
    """The state of the action."""

    reason: Optional[str] = UNSET
    """The reason for the state."""


class ExperimentActionStateDict(TypedDict):
    status: NotRequired[StatusExperimentActionStateOrStr]
    reason: NotRequired[str]
