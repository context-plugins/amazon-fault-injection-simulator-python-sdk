from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resolved_target import ResolvedTarget, ResolvedTargetDict


class ListExperimentResolvedTargetsResponse(SdkBaseModel):
    resolved_targets: Optional[list[ResolvedTarget]] = Field(default=UNSET, alias="resolvedTargets")
    """The resolved targets."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListExperimentResolvedTargetsResponseDict(TypedDict):
    resolved_targets: NotRequired[list[ResolvedTargetDict]]
    next_token: NotRequired[str]
