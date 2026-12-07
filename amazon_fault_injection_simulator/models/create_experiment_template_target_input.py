from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_target_input_filter import (
    ExperimentTemplateTargetInputFilter,
    ExperimentTemplateTargetInputFilterDict,
)


class CreateExperimentTemplateTargetInput(SdkBaseModel):
    resource_type: str = Field(alias="resourceType")
    """The resource type. The resource type must be supported for the specified action."""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """The Amazon Resource Names (ARNs) of the resources."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The tags for the target resources."""

    filters: Optional[list[ExperimentTemplateTargetInputFilter]] = UNSET
    """The filters to apply to identify target resources using specific attributes."""

    selection_mode: str = Field(alias="selectionMode")
    """Scopes the identified resources to a specific count of the resources at random, or a percentage of the resources.
    All identified resources are included in the target. ALL - Run the action on all identified targets. This is the
    default. COUNT(n) - Run the action on the specified number of targets, chosen from the identified targets at random.
    For example, COUNT(1) selects one of the targets. PERCENT(n) - Run the action on the specified percentage of
    targets, chosen from the identified targets at random. For example, PERCENT(25) selects 25% of the targets."""

    parameters: Optional[dict[str, str]] = UNSET
    """The resource type parameters."""


class CreateExperimentTemplateTargetInputDict(TypedDict):
    resource_type: str
    resource_arns: NotRequired[list[str]]
    resource_tags: NotRequired[dict[str, str]]
    filters: NotRequired[list[ExperimentTemplateTargetInputFilterDict]]
    selection_mode: str
    parameters: NotRequired[dict[str, str]]
