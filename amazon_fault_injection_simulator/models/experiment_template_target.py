from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_target_filter import ExperimentTemplateTargetFilter, ExperimentTemplateTargetFilterDict


class ExperimentTemplateTarget(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type."""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """The Amazon Resource Names (ARNs) of the targets."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The tags for the target resources."""

    filters: Optional[list[ExperimentTemplateTargetFilter]] = UNSET
    """The filters to apply to identify target resources using specific attributes."""

    selection_mode: Optional[str] = Field(default=UNSET, alias="selectionMode")
    """Scopes the identified resources to a specific count or percentage."""

    parameters: Optional[dict[str, str]] = UNSET
    """The resource type parameters."""


class ExperimentTemplateTargetDict(TypedDict):
    resource_type: NotRequired[str]
    resource_arns: NotRequired[list[str]]
    resource_tags: NotRequired[dict[str, str]]
    filters: NotRequired[list[ExperimentTemplateTargetFilterDict]]
    selection_mode: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
