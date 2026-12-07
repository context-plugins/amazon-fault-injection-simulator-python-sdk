from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment import Experiment, ExperimentDict


class StopExperimentResponse(SdkBaseModel):
    experiment: Optional[Experiment] = UNSET


class StopExperimentResponseDict(TypedDict):
    experiment: NotRequired[ExperimentDict]
