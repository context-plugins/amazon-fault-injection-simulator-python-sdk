from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountTargetingAwsFaultInjectionSimulatorExperimentsApi(str, Enum):
    """The account targeting setting for an experiment."""

    SINGLE_ACCOUNT = "single-account"
    MULTI_ACCOUNT = "multi-account"

    __str__ = str.__str__


AccountTargetingAwsFaultInjectionSimulatorExperimentsApiOrStr: TypeAlias = Annotated[
    AccountTargetingAwsFaultInjectionSimulatorExperimentsApi | str,
    open_enum_validator(AccountTargetingAwsFaultInjectionSimulatorExperimentsApi),
]
