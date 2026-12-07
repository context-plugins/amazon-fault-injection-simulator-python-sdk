from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateExperimentTemplateStopConditionInput(SdkBaseModel):
    source: str
    """The source for the stop condition. Specify aws:cloudwatch:alarm if the stop condition is defined by a CloudWatch
    alarm. Specify none if there is no stop condition."""

    value: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the CloudWatch alarm."""


class UpdateExperimentTemplateStopConditionInputDict(TypedDict):
    source: str
    value: NotRequired[str]
