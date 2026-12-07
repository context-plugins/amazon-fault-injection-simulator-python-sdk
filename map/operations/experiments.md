<!-- Generated file — do not edit; regenerated with the SDK. -->

# Experiments — operations

Accessor: `client.experiments` · Source: `amazon_fault_injection_simulator/apis/experiments.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.experiments.get_experiment

- **Route**: `GET /experiments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_experiment(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetExperimentResponse`
- **Returns (raw)**: `ApiResult[GetExperimentResponse, GetExperimentErrorBody]`
- **Error**: `GetExperimentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetExperimentResponse` | `amazon_fault_injection_simulator/models/get_experiment_response.py` |
| `GetExperimentErrorBody` | `amazon_fault_injection_simulator/errors/get_experiment_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.experiments.list_experiments

- **Route**: `GET /experiments`
- **Auth**: `sigv4`
- **Signature**: `def list_experiments(*, max_results: int | None = None, next_token: str | None = None, experiment_template_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `experiment_template_id` — query `experimentTemplateId`
- **Returns (parsed)**: `ListExperimentsResponse`
- **Returns (raw)**: `ApiResult[ListExperimentsResponse, ListExperimentsErrorBody]`
- **Error**: `ListExperimentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExperimentsResponse` | `amazon_fault_injection_simulator/models/list_experiments_response.py` |
| `ListExperimentsErrorBody` | `amazon_fault_injection_simulator/errors/list_experiments_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |

### client.experiments.start_experiment

- **Route**: `POST /experiments`
- **Auth**: `sigv4`
- **Signature**: `def start_experiment(*, body: ExperimentsRequest | ExperimentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartExperimentResponse`
- **Returns (raw)**: `ApiResult[StartExperimentResponse, StartExperimentErrorBody]`
- **Error**: `StartExperimentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExperimentsRequest` | `amazon_fault_injection_simulator/models/experiments_request.py` |
| `ExperimentsRequestDict` | `amazon_fault_injection_simulator/models/experiments_request.py` |
| `StartExperimentResponse` | `amazon_fault_injection_simulator/models/start_experiment_response.py` |
| `StartExperimentErrorBody` | `amazon_fault_injection_simulator/errors/start_experiment_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_fault_injection_simulator/models/conflict_exception.py` |

### client.experiments.stop_experiment

- **Route**: `DELETE /experiments/{id}`
- **Auth**: `sigv4`
- **Signature**: `def stop_experiment(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `StopExperimentResponse`
- **Returns (raw)**: `ApiResult[StopExperimentResponse, StopExperimentErrorBody]`
- **Error**: `StopExperimentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopExperimentResponse` | `amazon_fault_injection_simulator/models/stop_experiment_response.py` |
| `StopExperimentErrorBody` | `amazon_fault_injection_simulator/errors/stop_experiment_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

