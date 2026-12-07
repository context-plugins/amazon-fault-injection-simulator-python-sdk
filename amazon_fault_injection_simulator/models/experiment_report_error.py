from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentReportError(SdkBaseModel):
    code: Optional[str] = UNSET
    """The error code for the failed experiment report generation."""


class ExperimentReportErrorDict(TypedDict):
    code: NotRequired[str]
