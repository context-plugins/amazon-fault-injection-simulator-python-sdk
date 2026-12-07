<!-- Generated file — do not edit; regenerated with the SDK. -->

# TargetResourceTypes — operations

Accessor: `client.target_resource_types` · Source: `amazon_fault_injection_simulator/apis/target_resource_types.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.target_resource_types.get_target_resource_type

- **Route**: `GET /targetResourceTypes/{resourceType}`
- **Auth**: `sigv4`
- **Signature**: `def get_target_resource_type(resource_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`
- **Params**: `resource_type` — path `resourceType`
- **Returns (parsed)**: `GetTargetResourceTypeResponse`
- **Returns (raw)**: `ApiResult[GetTargetResourceTypeResponse, GetTargetResourceTypeErrorBody]`
- **Error**: `GetTargetResourceTypeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTargetResourceTypeResponse` | `amazon_fault_injection_simulator/models/get_target_resource_type_response.py` |
| `GetTargetResourceTypeErrorBody` | `amazon_fault_injection_simulator/errors/get_target_resource_type_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.target_resource_types.list_target_resource_types

- **Route**: `GET /targetResourceTypes`
- **Auth**: `sigv4`
- **Signature**: `def list_target_resource_types(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListTargetResourceTypesResponse`
- **Returns (raw)**: `ApiResult[ListTargetResourceTypesResponse, ListTargetResourceTypesErrorBody]`
- **Error**: `ListTargetResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTargetResourceTypesResponse` | `amazon_fault_injection_simulator/models/list_target_resource_types_response.py` |
| `ListTargetResourceTypesErrorBody` | `amazon_fault_injection_simulator/errors/list_target_resource_types_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |

