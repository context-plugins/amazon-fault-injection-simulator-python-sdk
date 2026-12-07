from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .experiment_options import ExperimentOptions, ExperimentOptionsDict
from .experiment_state import ExperimentState, ExperimentStateDict


class ExperimentSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the experiment."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the experiment."""

    experiment_template_id: Optional[str] = Field(default=UNSET, alias="experimentTemplateId")
    """The ID of the experiment template."""

    state: Optional[ExperimentState] = UNSET
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time that the experiment was created."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags for the experiment."""

    experiment_options: Optional[ExperimentOptions] = Field(default=UNSET, alias="experimentOptions")


class ExperimentSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    experiment_template_id: NotRequired[str]
    state: NotRequired[ExperimentStateDict]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    experiment_options: NotRequired[ExperimentOptionsDict]
