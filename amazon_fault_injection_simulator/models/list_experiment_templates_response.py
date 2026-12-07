from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_summary import ExperimentTemplateSummary, ExperimentTemplateSummaryDict


class ListExperimentTemplatesResponse(SdkBaseModel):
    experiment_templates: Optional[list[ExperimentTemplateSummary]] = Field(default=UNSET, alias="experimentTemplates")
    """The experiment templates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListExperimentTemplatesResponseDict(TypedDict):
    experiment_templates: NotRequired[list[ExperimentTemplateSummaryDict]]
    next_token: NotRequired[str]
