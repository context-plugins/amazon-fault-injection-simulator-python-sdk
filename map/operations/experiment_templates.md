<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExperimentTemplates — operations

Accessor: `client.experiment_templates` · Source: `amazon_fault_injection_simulator/apis/experiment_templates.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.experiment_templates.create_experiment_template

- **Route**: `POST /experimentTemplates`
- **Auth**: `sigv4`
- **Signature**: `def create_experiment_template(*, body: ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateExperimentTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateExperimentTemplateResponse, CreateExperimentTemplateErrorBody]`
- **Error**: `CreateExperimentTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExperimentTemplatesRequest` | `amazon_fault_injection_simulator/models/experiment_templates_request.py` |
| `ExperimentTemplatesRequestDict` | `amazon_fault_injection_simulator/models/experiment_templates_request.py` |
| `CreateExperimentTemplateResponse` | `amazon_fault_injection_simulator/models/create_experiment_template_response.py` |
| `CreateExperimentTemplateErrorBody` | `amazon_fault_injection_simulator/errors/create_experiment_template_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_fault_injection_simulator/models/conflict_exception.py` |

### client.experiment_templates.delete_experiment_template

- **Route**: `DELETE /experimentTemplates/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_experiment_template(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DeleteExperimentTemplateResponse`
- **Returns (raw)**: `ApiResult[DeleteExperimentTemplateResponse, DeleteExperimentTemplateErrorBody]`
- **Error**: `DeleteExperimentTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteExperimentTemplateResponse` | `amazon_fault_injection_simulator/models/delete_experiment_template_response.py` |
| `DeleteExperimentTemplateErrorBody` | `amazon_fault_injection_simulator/errors/delete_experiment_template_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.experiment_templates.get_experiment_template

- **Route**: `GET /experimentTemplates/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_experiment_template(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetExperimentTemplateResponse`
- **Returns (raw)**: `ApiResult[GetExperimentTemplateResponse, GetExperimentTemplateErrorBody]`
- **Error**: `GetExperimentTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetExperimentTemplateResponse` | `amazon_fault_injection_simulator/models/get_experiment_template_response.py` |
| `GetExperimentTemplateErrorBody` | `amazon_fault_injection_simulator/errors/get_experiment_template_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.experiment_templates.list_experiment_templates

- **Route**: `GET /experimentTemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_experiment_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListExperimentTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListExperimentTemplatesResponse, ListExperimentTemplatesErrorBody]`
- **Error**: `ListExperimentTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExperimentTemplatesResponse` | `amazon_fault_injection_simulator/models/list_experiment_templates_response.py` |
| `ListExperimentTemplatesErrorBody` | `amazon_fault_injection_simulator/errors/list_experiment_templates_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |

### client.experiment_templates.update_experiment_template

- **Route**: `PATCH /experimentTemplates/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_experiment_template(id_: str, *, body: ExperimentTemplatesRequestUpdateExperimentTemplate | ExperimentTemplatesRequestUpdateExperimentTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateExperimentTemplateResponse`
- **Returns (raw)**: `ApiResult[UpdateExperimentTemplateResponse, UpdateExperimentTemplateErrorBody]`
- **Error**: `UpdateExperimentTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExperimentTemplatesRequestUpdateExperimentTemplate` | `amazon_fault_injection_simulator/models/experiment_templates_request_update_experiment_template.py` |
| `ExperimentTemplatesRequestUpdateExperimentTemplateDict` | `amazon_fault_injection_simulator/models/experiment_templates_request_update_experiment_template.py` |
| `UpdateExperimentTemplateResponse` | `amazon_fault_injection_simulator/models/update_experiment_template_response.py` |
| `UpdateExperimentTemplateErrorBody` | `amazon_fault_injection_simulator/errors/update_experiment_template_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

