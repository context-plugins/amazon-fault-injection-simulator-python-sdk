from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class ActionSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the action."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the action."""

    description: Optional[str] = UNSET
    """The description for the action."""

    targets: Optional[dict[str, ActionTarget]] = UNSET
    """The targets for the action."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags for the action."""


class ActionSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    targets: NotRequired[dict[str, ActionTargetDict]]
    tags: NotRequired[dict[str, str]]
