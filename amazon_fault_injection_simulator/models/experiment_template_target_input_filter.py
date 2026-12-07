from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExperimentTemplateTargetInputFilter(SdkBaseModel):
    path: str
    """The attribute path for the filter."""

    values: list[str]
    """The attribute values for the filter."""


class ExperimentTemplateTargetInputFilterDict(TypedDict):
    path: str
    values: list[str]
