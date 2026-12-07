from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .experiment_error import ExperimentError, ExperimentErrorDict


class ExperimentState(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """The state of the experiment."""

    reason: Optional[str] = UNSET
    """The reason for the state."""

    error: Optional[ExperimentError] = UNSET


class ExperimentStateDict(TypedDict):
    status: NotRequired[StatusOrStr]
    reason: NotRequired[str]
    error: NotRequired[ExperimentErrorDict]
