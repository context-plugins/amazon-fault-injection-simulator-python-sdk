from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.validation_exception import ValidationException

ListExperimentTemplatesErrorBody: TypeAlias = ValidationException | RawError


@dataclass(frozen=True, slots=True)
class _ListExperimentTemplatesError:
    def map(self, status_code: int, content: bytes) -> ListExperimentTemplatesErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case _:
                return RawError(status_code, content)


list_experiment_templates_error_mapper: Final[
    ErrorMapper[ListExperimentTemplatesErrorBody]
] = _ListExperimentTemplatesError()
