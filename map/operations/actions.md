<!-- Generated file — do not edit; regenerated with the SDK. -->

# Actions — operations

Accessor: `client.actions` · Source: `amazon_fault_injection_simulator/apis/actions.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.actions.get_action

- **Route**: `GET /actions/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_action(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetActionResponse`
- **Returns (raw)**: `ApiResult[GetActionResponse, GetActionErrorBody]`
- **Error**: `GetActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetActionResponse` | `amazon_fault_injection_simulator/models/get_action_response.py` |
| `GetActionErrorBody` | `amazon_fault_injection_simulator/errors/get_action_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.actions.list_actions

- **Route**: `GET /actions`
- **Auth**: `sigv4`
- **Signature**: `def list_actions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListActionsResponse`
- **Returns (raw)**: `ApiResult[ListActionsResponse, ListActionsErrorBody]`
- **Error**: `ListActionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListActionsResponse` | `amazon_fault_injection_simulator/models/list_actions_response.py` |
| `ListActionsErrorBody` | `amazon_fault_injection_simulator/errors/list_actions_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |

