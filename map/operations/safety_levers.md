<!-- Generated file — do not edit; regenerated with the SDK. -->

# SafetyLevers — operations

Accessor: `client.safety_levers` · Source: `amazon_fault_injection_simulator/apis/safety_levers.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.safety_levers.get_safety_lever

- **Route**: `GET /safetyLevers/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_safety_lever(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetSafetyLeverResponse`
- **Returns (raw)**: `ApiResult[GetSafetyLeverResponse, GetSafetyLeverErrorBody]`
- **Error**: `GetSafetyLeverErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSafetyLeverResponse` | `amazon_fault_injection_simulator/models/get_safety_lever_response.py` |
| `GetSafetyLeverErrorBody` | `amazon_fault_injection_simulator/errors/get_safety_lever_error.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.safety_levers.update_safety_lever_state

- **Route**: `PATCH /safetyLevers/{id}/state`
- **Auth**: `sigv4`
- **Signature**: `def update_safety_lever_state(id_: str, *, body: SafetyLeversStateRequest | SafetyLeversStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateSafetyLeverStateResponse`
- **Returns (raw)**: `ApiResult[UpdateSafetyLeverStateResponse, UpdateSafetyLeverStateErrorBody]`
- **Error**: `UpdateSafetyLeverStateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SafetyLeversStateRequest` | `amazon_fault_injection_simulator/models/safety_levers_state_request.py` |
| `SafetyLeversStateRequestDict` | `amazon_fault_injection_simulator/models/safety_levers_state_request.py` |
| `UpdateSafetyLeverStateResponse` | `amazon_fault_injection_simulator/models/update_safety_lever_state_response.py` |
| `UpdateSafetyLeverStateErrorBody` | `amazon_fault_injection_simulator/errors/update_safety_lever_state_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_fault_injection_simulator/models/conflict_exception.py` |

