from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionParameter(SdkBaseModel):
    description: Optional[str] = UNSET
    """The parameter description."""

    required: Optional[bool] = UNSET
    """Indicates whether the parameter is required."""


class ActionParameterDict(TypedDict):
    description: NotRequired[str]
    required: NotRequired[bool]
