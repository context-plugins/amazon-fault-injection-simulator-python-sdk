from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_summary import ExperimentSummary, ExperimentSummaryDict


class ListExperimentsResponse(SdkBaseModel):
    experiments: Optional[list[ExperimentSummary]] = UNSET
    """The experiments."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListExperimentsResponseDict(TypedDict):
    experiments: NotRequired[list[ExperimentSummaryDict]]
    next_token: NotRequired[str]
