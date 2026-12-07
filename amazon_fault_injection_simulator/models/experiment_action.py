from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .experiment_action_state import ExperimentActionState, ExperimentActionStateDict


class ExperimentAction(SdkBaseModel):
    action_id: Optional[str] = Field(default=UNSET, alias="actionId")
    """The ID of the action."""

    description: Optional[str] = UNSET
    """The description for the action."""

    parameters: Optional[dict[str, str]] = UNSET
    """The parameters for the action."""

    targets: Optional[dict[str, str]] = UNSET
    """The targets for the action."""

    start_after: Optional[list[str]] = Field(default=UNSET, alias="startAfter")
    """The name of the action that must be completed before this action starts."""

    state: Optional[ExperimentActionState] = UNSET
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time that the action started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time that the action ended."""


class ExperimentActionDict(TypedDict):
    action_id: NotRequired[str]
    description: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
    targets: NotRequired[dict[str, str]]
    start_after: NotRequired[list[str]]
    state: NotRequired[ExperimentActionStateDict]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
