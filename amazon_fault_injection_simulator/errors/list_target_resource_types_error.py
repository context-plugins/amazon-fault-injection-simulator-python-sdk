from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.validation_exception import ValidationException

ListTargetResourceTypesErrorBody: TypeAlias = ValidationException | RawError


@dataclass(frozen=True, slots=True)
class _ListTargetResourceTypesError:
    def map(self, status_code: int, content: bytes) -> ListTargetResourceTypesErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case _:
                return RawError(status_code, content)


list_target_resource_types_error_mapper: Final[
    ErrorMapper[ListTargetResourceTypesErrorBody]
] = _ListTargetResourceTypesError()
