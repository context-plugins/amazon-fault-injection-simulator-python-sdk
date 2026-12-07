from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.actions_mode_start_experiment_experiment_options_input import (
    ActionsModeStartExperimentExperimentOptionsInputOrStr,
)


class StartExperimentExperimentOptionsInput(SdkBaseModel):
    actions_mode: Optional[ActionsModeStartExperimentExperimentOptionsInputOrStr] = Field(
        default=UNSET, alias="actionsMode"
    )
    """Specifies the actions mode for experiment options."""


class StartExperimentExperimentOptionsInputDict(TypedDict):
    actions_mode: NotRequired[ActionsModeStartExperimentExperimentOptionsInputOrStr]
