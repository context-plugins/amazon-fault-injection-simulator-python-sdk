<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_fault_injection_simulator/apis/operations.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.list_experiment_resolved_targets

- **Route**: `GET /experiments/{experimentId}/resolvedTargets`
- **Auth**: `sigv4`
- **Signature**: `def list_experiment_resolved_targets(experiment_id: str, *, max_results: int | None = None, next_token: str | None = None, target_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_id`
- **Params**: `experiment_id` — path `experimentId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `target_name` — query `targetName`
- **Returns (parsed)**: `ListExperimentResolvedTargetsResponse`
- **Returns (raw)**: `ApiResult[ListExperimentResolvedTargetsResponse, ListExperimentResolvedTargetsErrorBody]`
- **Error**: `ListExperimentResolvedTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExperimentResolvedTargetsResponse` | `amazon_fault_injection_simulator/models/list_experiment_resolved_targets_response.py` |
| `ListExperimentResolvedTargetsErrorBody` | `amazon_fault_injection_simulator/errors/list_experiment_resolved_targets_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

