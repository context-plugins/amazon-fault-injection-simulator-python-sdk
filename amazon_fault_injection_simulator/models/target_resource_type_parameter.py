from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetResourceTypeParameter(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the parameter."""

    required: Optional[bool] = UNSET
    """Indicates whether the parameter is required."""


class TargetResourceTypeParameterDict(TypedDict):
    description: NotRequired[str]
    required: NotRequired[bool]
