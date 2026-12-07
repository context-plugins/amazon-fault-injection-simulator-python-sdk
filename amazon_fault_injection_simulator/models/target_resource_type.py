from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_resource_type_parameter import TargetResourceTypeParameter, TargetResourceTypeParameterDict


class TargetResourceType(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type."""

    description: Optional[str] = UNSET
    """A description of the resource type."""

    parameters: Optional[dict[str, TargetResourceTypeParameter]] = UNSET
    """The parameters for the resource type."""


class TargetResourceTypeDict(TypedDict):
    resource_type: NotRequired[str]
    description: NotRequired[str]
    parameters: NotRequired[dict[str, TargetResourceTypeParameterDict]]
