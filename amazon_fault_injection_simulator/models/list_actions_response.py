from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_summary import ActionSummary, ActionSummaryDict


class ListActionsResponse(SdkBaseModel):
    actions: Optional[list[ActionSummary]] = UNSET
    """The actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListActionsResponseDict(TypedDict):
    actions: NotRequired[list[ActionSummaryDict]]
    next_token: NotRequired[str]
