from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template import ExperimentTemplate, ExperimentTemplateDict


class CreateExperimentTemplateResponse(SdkBaseModel):
    experiment_template: Optional[ExperimentTemplate] = Field(default=UNSET, alias="experimentTemplate")


class CreateExperimentTemplateResponseDict(TypedDict):
    experiment_template: NotRequired[ExperimentTemplateDict]
