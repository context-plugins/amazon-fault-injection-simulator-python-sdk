from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_parameter import ActionParameter, ActionParameterDict
from .action_target import ActionTarget, ActionTargetDict


class Action(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the action."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the action."""

    description: Optional[str] = UNSET
    """The description for the action."""

    parameters: Optional[dict[str, ActionParameter]] = UNSET
    """The action parameters, if applicable."""

    targets: Optional[dict[str, ActionTarget]] = UNSET
    """The supported targets for the action."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags for the action."""


class ActionDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    parameters: NotRequired[dict[str, ActionParameterDict]]
    targets: NotRequired[dict[str, ActionTargetDict]]
    tags: NotRequired[dict[str, str]]
