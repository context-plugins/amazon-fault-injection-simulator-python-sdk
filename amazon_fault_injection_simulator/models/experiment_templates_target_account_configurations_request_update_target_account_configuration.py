from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM role for the target account."""

    description: Optional[str] = UNSET
    """The description of the target account."""


class ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict(TypedDict):
    role_arn: NotRequired[str]
    description: NotRequired[str]
