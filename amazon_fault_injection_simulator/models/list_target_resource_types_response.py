from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_resource_type_summary import TargetResourceTypeSummary, TargetResourceTypeSummaryDict


class ListTargetResourceTypesResponse(SdkBaseModel):
    target_resource_types: Optional[list[TargetResourceTypeSummary]] = Field(default=UNSET, alias="targetResourceTypes")
    """The target resource types."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListTargetResourceTypesResponseDict(TypedDict):
    target_resource_types: NotRequired[list[TargetResourceTypeSummaryDict]]
    next_token: NotRequired[str]
