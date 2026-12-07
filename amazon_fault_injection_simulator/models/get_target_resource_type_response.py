from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_resource_type import TargetResourceType, TargetResourceTypeDict


class GetTargetResourceTypeResponse(SdkBaseModel):
    target_resource_type: Optional[TargetResourceType] = Field(default=UNSET, alias="targetResourceType")


class GetTargetResourceTypeResponseDict(TypedDict):
    target_resource_type: NotRequired[TargetResourceTypeDict]
