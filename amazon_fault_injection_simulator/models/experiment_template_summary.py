from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ExperimentTemplateSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the experiment template."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the experiment template."""

    description: Optional[str] = UNSET
    """The description of the experiment template."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time that the experiment template was created."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdateTime")
    """The time that the experiment template was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags for the experiment template."""


class ExperimentTemplateSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_update_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
