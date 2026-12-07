from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.validation_exception import ValidationException

ListExperimentsErrorBody: TypeAlias = ValidationException | RawError


@dataclass(frozen=True, slots=True)
class _ListExperimentsError:
    def map(self, status_code: int, content: bytes) -> ListExperimentsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case _:
                return RawError(status_code, content)


list_experiments_error_mapper: Final[ErrorMapper[ListExperimentsErrorBody]] = _ListExperimentsError()
