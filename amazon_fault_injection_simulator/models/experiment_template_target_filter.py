from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentTemplateTargetFilter(SdkBaseModel):
    path: Optional[str] = UNSET
    """The attribute path for the filter."""

    values: Optional[list[str]] = UNSET
    """The attribute values for the filter."""


class ExperimentTemplateTargetFilterDict(TypedDict):
    path: NotRequired[str]
    values: NotRequired[list[str]]
