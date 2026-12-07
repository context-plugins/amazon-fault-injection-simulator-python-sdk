from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountTargeting(str, Enum):
    """Specifies the account targeting setting for experiment options."""

    SINGLE_ACCOUNT = "single-account"
    MULTI_ACCOUNT = "multi-account"

    __str__ = str.__str__


AccountTargetingOrStr: TypeAlias = Annotated[AccountTargeting | str, open_enum_validator(AccountTargeting)]
