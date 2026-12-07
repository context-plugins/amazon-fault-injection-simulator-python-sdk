from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.validation_exception import ValidationException

ListExperimentResolvedTargetsErrorBody: TypeAlias = ValidationException | ResourceNotFoundException | RawError


@dataclass(frozen=True, slots=True)
class _ListExperimentResolvedTargetsError:
    def map(self, status_code: int, content: bytes) -> ListExperimentResolvedTargetsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


list_experiment_resolved_targets_error_mapper: Final[
    ErrorMapper[ListExperimentResolvedTargetsErrorBody]
] = _ListExperimentResolvedTargetsError()
