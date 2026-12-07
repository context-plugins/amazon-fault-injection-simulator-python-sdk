from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.validation_exception import ValidationException

UpdateExperimentTemplateErrorBody: TypeAlias = (
    ValidationException | ServiceQuotaExceededException | ResourceNotFoundException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateExperimentTemplateError:
    def map(self, status_code: int, content: bytes) -> UpdateExperimentTemplateErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


update_experiment_template_error_mapper: Final[
    ErrorMapper[UpdateExperimentTemplateErrorBody]
] = _UpdateExperimentTemplateError()
