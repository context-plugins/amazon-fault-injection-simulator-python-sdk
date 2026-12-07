from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.resource_not_found_exception import ResourceNotFoundException

GetSafetyLeverErrorBody: TypeAlias = ResourceNotFoundException | RawError


@dataclass(frozen=True, slots=True)
class _GetSafetyLeverError:
    def map(self, status_code: int, content: bytes) -> GetSafetyLeverErrorBody:
        match status_code:
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


get_safety_lever_error_mapper: Final[ErrorMapper[GetSafetyLeverErrorBody]] = _GetSafetyLeverError()
