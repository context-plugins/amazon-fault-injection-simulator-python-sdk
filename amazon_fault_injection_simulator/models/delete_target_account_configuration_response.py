from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_account_configuration import TargetAccountConfiguration, TargetAccountConfigurationDict


class DeleteTargetAccountConfigurationResponse(SdkBaseModel):
    target_account_configuration: Optional[TargetAccountConfiguration] = Field(
        default=UNSET, alias="targetAccountConfiguration"
    )


class DeleteTargetAccountConfigurationResponseDict(TypedDict):
    target_account_configuration: NotRequired[TargetAccountConfigurationDict]
