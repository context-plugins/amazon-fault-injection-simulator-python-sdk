<!-- Generated file — do not edit; regenerated with the SDK. -->

# Targetaccountconfigurations — operations

Accessor: `client.targetaccountconfigurations` · Source: `amazon_fault_injection_simulator/apis/targetaccountconfigurations.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.targetaccountconfigurations.create_target_account_configuration

- **Route**: `POST /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}`
- **Auth**: `sigv4`
- **Signature**: `def create_target_account_configuration(experiment_template_id: str, account_id: str, *, body: ExperimentTemplatesTargetAccountConfigurationsRequest | ExperimentTemplatesTargetAccountConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_template_id`, `account_id`
- **Params**: `experiment_template_id` — path `experimentTemplateId` · `account_id` — path `accountId` · `body` — JSON body
- **Returns (parsed)**: `CreateTargetAccountConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateTargetAccountConfigurationResponse, CreateTargetAccountConfigurationErrorBody]`
- **Error**: `CreateTargetAccountConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExperimentTemplatesTargetAccountConfigurationsRequest` | `amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request.py` |
| `ExperimentTemplatesTargetAccountConfigurationsRequestDict` | `amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request.py` |
| `CreateTargetAccountConfigurationResponse` | `amazon_fault_injection_simulator/models/create_target_account_configuration_response.py` |
| `CreateTargetAccountConfigurationErrorBody` | `amazon_fault_injection_simulator/errors/create_target_account_configuration_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_fault_injection_simulator/models/conflict_exception.py` |

### client.targetaccountconfigurations.delete_target_account_configuration

- **Route**: `DELETE /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_target_account_configuration(experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_template_id`, `account_id`
- **Params**: `experiment_template_id` — path `experimentTemplateId` · `account_id` — path `accountId`
- **Returns (parsed)**: `DeleteTargetAccountConfigurationResponse`
- **Returns (raw)**: `ApiResult[DeleteTargetAccountConfigurationResponse, DeleteTargetAccountConfigurationErrorBody]`
- **Error**: `DeleteTargetAccountConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTargetAccountConfigurationResponse` | `amazon_fault_injection_simulator/models/delete_target_account_configuration_response.py` |
| `DeleteTargetAccountConfigurationErrorBody` | `amazon_fault_injection_simulator/errors/delete_target_account_configuration_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.targetaccountconfigurations.get_experiment_target_account_configuration

- **Route**: `GET /experiments/{experimentId}/targetAccountConfigurations/{accountId}`
- **Auth**: `sigv4`
- **Signature**: `def get_experiment_target_account_configuration(experiment_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_id`, `account_id`
- **Params**: `experiment_id` — path `experimentId` · `account_id` — path `accountId`
- **Returns (parsed)**: `GetExperimentTargetAccountConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetExperimentTargetAccountConfigurationResponse, GetExperimentTargetAccountConfigurationErrorBody]`
- **Error**: `GetExperimentTargetAccountConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetExperimentTargetAccountConfigurationResponse` | `amazon_fault_injection_simulator/models/get_experiment_target_account_configuration_response.py` |
| `GetExperimentTargetAccountConfigurationErrorBody` | `amazon_fault_injection_simulator/errors/get_experiment_target_account_configuration_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.targetaccountconfigurations.get_target_account_configuration

- **Route**: `GET /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}`
- **Auth**: `sigv4`
- **Signature**: `def get_target_account_configuration(experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_template_id`, `account_id`
- **Params**: `experiment_template_id` — path `experimentTemplateId` · `account_id` — path `accountId`
- **Returns (parsed)**: `GetTargetAccountConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetTargetAccountConfigurationResponse, GetTargetAccountConfigurationErrorBody]`
- **Error**: `GetTargetAccountConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTargetAccountConfigurationResponse` | `amazon_fault_injection_simulator/models/get_target_account_configuration_response.py` |
| `GetTargetAccountConfigurationErrorBody` | `amazon_fault_injection_simulator/errors/get_target_account_configuration_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.targetaccountconfigurations.list_experiment_target_account_configurations

- **Route**: `GET /experiments/{experimentId}/targetAccountConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def list_experiment_target_account_configurations(experiment_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_id`
- **Params**: `experiment_id` — path `experimentId` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListExperimentTargetAccountConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListExperimentTargetAccountConfigurationsResponse, ListExperimentTargetAccountConfigurationsErrorBody]`
- **Error**: `ListExperimentTargetAccountConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExperimentTargetAccountConfigurationsResponse` | `amazon_fault_injection_simulator/models/list_experiment_target_account_configurations_response.py` |
| `ListExperimentTargetAccountConfigurationsErrorBody` | `amazon_fault_injection_simulator/errors/list_experiment_target_account_configurations_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.targetaccountconfigurations.list_target_account_configurations

- **Route**: `GET /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def list_target_account_configurations(experiment_template_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_template_id`
- **Params**: `experiment_template_id` — path `experimentTemplateId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListTargetAccountConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListTargetAccountConfigurationsResponse, ListTargetAccountConfigurationsErrorBody]`
- **Error**: `ListTargetAccountConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTargetAccountConfigurationsResponse` | `amazon_fault_injection_simulator/models/list_target_account_configurations_response.py` |
| `ListTargetAccountConfigurationsErrorBody` | `amazon_fault_injection_simulator/errors/list_target_account_configurations_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

### client.targetaccountconfigurations.update_target_account_configuration

- **Route**: `PATCH /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}`
- **Auth**: `sigv4`
- **Signature**: `def update_target_account_configuration(experiment_template_id: str, account_id: str, *, body: ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `experiment_template_id`, `account_id`
- **Params**: `experiment_template_id` — path `experimentTemplateId` · `account_id` — path `accountId` · `body` — JSON body
- **Returns (parsed)**: `UpdateTargetAccountConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateTargetAccountConfigurationResponse, UpdateTargetAccountConfigurationErrorBody]`
- **Error**: `UpdateTargetAccountConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration` | `amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request_update_target_account_configuration.py` |
| `ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict` | `amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request_update_target_account_configuration.py` |
| `UpdateTargetAccountConfigurationResponse` | `amazon_fault_injection_simulator/models/update_target_account_configuration_response.py` |
| `UpdateTargetAccountConfigurationErrorBody` | `amazon_fault_injection_simulator/errors/update_target_account_configuration_error.py` |
| `ValidationException` | `amazon_fault_injection_simulator/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_fault_injection_simulator/models/resource_not_found_exception.py` |

