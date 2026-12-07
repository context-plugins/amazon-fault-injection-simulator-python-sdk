from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateExperimentTemplateActionInput(SdkBaseModel):
    action_id: str = Field(alias="actionId")
    """The ID of the action. The format of the action ID is: aws:service-name:action-type."""

    description: Optional[str] = UNSET
    """A description for the action."""

    parameters: Optional[dict[str, str]] = UNSET
    """The parameters for the action, if applicable."""

    targets: Optional[dict[str, str]] = UNSET
    """The targets for the action."""

    start_after: Optional[list[str]] = Field(default=UNSET, alias="startAfter")
    """The name of the action that must be completed before the current action starts. Omit this parameter to run the
    action at the start of the experiment."""


class CreateExperimentTemplateActionInputDict(TypedDict):
    action_id: str
    description: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
    targets: NotRequired[dict[str, str]]
    start_after: NotRequired[list[str]]
