from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountTargetingExperimentTemplateExperimentOptions(str, Enum):
    """The account targeting setting for an experiment template."""

    SINGLE_ACCOUNT = "single-account"
    MULTI_ACCOUNT = "multi-account"

    __str__ = str.__str__


AccountTargetingExperimentTemplateExperimentOptionsOrStr: TypeAlias = Annotated[
    AccountTargetingExperimentTemplateExperimentOptions | str,
    open_enum_validator(AccountTargetingExperimentTemplateExperimentOptions),
]
