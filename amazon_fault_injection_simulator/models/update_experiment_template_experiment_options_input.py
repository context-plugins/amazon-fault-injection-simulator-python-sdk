from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.empty_target_resolution_mode_update_experiment_template_experiment_options_input import (
    EmptyTargetResolutionModeUpdateExperimentTemplateExperimentOptionsInputOrStr,
)


class UpdateExperimentTemplateExperimentOptionsInput(SdkBaseModel):
    empty_target_resolution_mode: Optional[
        EmptyTargetResolutionModeUpdateExperimentTemplateExperimentOptionsInputOrStr
    ] = Field(default=UNSET, alias="emptyTargetResolutionMode")
    """The empty target resolution mode of the experiment template."""


class UpdateExperimentTemplateExperimentOptionsInputDict(TypedDict):
    empty_target_resolution_mode: NotRequired[
        EmptyTargetResolutionModeUpdateExperimentTemplateExperimentOptionsInputOrStr
    ]
