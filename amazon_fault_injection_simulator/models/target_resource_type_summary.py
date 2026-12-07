from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetResourceTypeSummary(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type."""

    description: Optional[str] = UNSET
    """A description of the resource type."""


class TargetResourceTypeSummaryDict(TypedDict):
    resource_type: NotRequired[str]
    description: NotRequired[str]
