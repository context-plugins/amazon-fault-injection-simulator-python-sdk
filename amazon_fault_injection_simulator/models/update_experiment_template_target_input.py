from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_target_input_filter import (
    ExperimentTemplateTargetInputFilter,
    ExperimentTemplateTargetInputFilterDict,
)


class UpdateExperimentTemplateTargetInput(SdkBaseModel):
    resource_type: str = Field(alias="resourceType")
    """The resource type. The resource type must be supported for the specified action."""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """The Amazon Resource Names (ARNs) of the targets."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The tags for the target resources."""

    filters: Optional[list[ExperimentTemplateTargetInputFilter]] = UNSET
    """The filters to apply to identify target resources using specific attributes."""

    selection_mode: str = Field(alias="selectionMode")
    """Scopes the identified resources to a specific count or percentage."""

    parameters: Optional[dict[str, str]] = UNSET
    """The resource type parameters."""


class UpdateExperimentTemplateTargetInputDict(TypedDict):
    resource_type: str
    resource_arns: NotRequired[list[str]]
    resource_tags: NotRequired[dict[str, str]]
    filters: NotRequired[list[ExperimentTemplateTargetInputFilterDict]]
    selection_mode: str
    parameters: NotRequired[dict[str, str]]
