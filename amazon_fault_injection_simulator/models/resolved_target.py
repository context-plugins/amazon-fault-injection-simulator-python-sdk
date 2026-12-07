from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResolvedTarget(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type of the target."""

    target_name: Optional[str] = Field(default=UNSET, alias="targetName")
    """The name of the target."""

    target_information: Optional[dict[str, str]] = Field(default=UNSET, alias="targetInformation")
    """Information about the target."""


class ResolvedTargetDict(TypedDict):
    resource_type: NotRequired[str]
    target_name: NotRequired[str]
    target_information: NotRequired[dict[str, str]]
