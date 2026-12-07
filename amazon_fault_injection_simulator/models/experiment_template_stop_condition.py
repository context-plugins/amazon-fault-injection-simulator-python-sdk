from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentTemplateStopCondition(SdkBaseModel):
    source: Optional[str] = UNSET
    """The source for the stop condition."""

    value: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the CloudWatch alarm, if applicable."""


class ExperimentTemplateStopConditionDict(TypedDict):
    source: NotRequired[str]
    value: NotRequired[str]
