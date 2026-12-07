from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentTemplatesTargetAccountConfigurationsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM role for the target account."""

    description: Optional[str] = UNSET
    """The description of the target account."""


class ExperimentTemplatesTargetAccountConfigurationsRequestDict(TypedDict):
    client_token: NotRequired[str]
    role_arn: str
    description: NotRequired[str]
