from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateExperimentTemplateActionInputItem(SdkBaseModel):
    action_id: Optional[str] = Field(default=UNSET, alias="actionId")
    """The ID of the action."""

    description: Optional[str] = UNSET
    """A description for the action."""

    parameters: Optional[dict[str, str]] = UNSET
    """The parameters for the action, if applicable."""

    targets: Optional[dict[str, str]] = UNSET
    """The targets for the action."""

    start_after: Optional[list[str]] = Field(default=UNSET, alias="startAfter")
    """The name of the action that must be completed before the current action starts. Omit this parameter to run the
    action at the start of the experiment."""


class UpdateExperimentTemplateActionInputItemDict(TypedDict):
    action_id: NotRequired[str]
    description: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
    targets: NotRequired[dict[str, str]]
    start_after: NotRequired[list[str]]
