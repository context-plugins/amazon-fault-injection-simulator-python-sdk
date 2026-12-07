from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_experiment_experiment_options_input import (
    StartExperimentExperimentOptionsInput,
    StartExperimentExperimentOptionsInputDict,
)


class ExperimentsRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    experiment_template_id: str = Field(alias="experimentTemplateId")
    """The ID of the experiment template."""

    experiment_options: Optional[StartExperimentExperimentOptionsInput] = Field(
        default=UNSET, alias="experimentOptions"
    )
    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the experiment."""


class ExperimentsRequestDict(TypedDict):
    client_token: str
    experiment_template_id: str
    experiment_options: NotRequired[StartExperimentExperimentOptionsInputDict]
    tags: NotRequired[dict[str, str]]
