from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentError(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services Account ID where the experiment failure occurred."""

    code: Optional[str] = UNSET
    """The error code for the failed experiment."""

    location: Optional[str] = UNSET
    """Context for the section of the experiment template that failed."""


class ExperimentErrorDict(TypedDict):
    account_id: NotRequired[str]
    code: NotRequired[str]
    location: NotRequired[str]
