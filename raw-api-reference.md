# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonFaultInjectionSimulatorClient](amazon_fault_injection_simulator/client.py)

## Actions

> Source: [Actions](amazon_fault_injection_simulator/apis/actions.py)

<details>
<summary><code>def get_action(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetActionResponse, GetActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified FIS action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.actions.with_raw_response.get_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetActionErrorBody
```

**Async**

```python
result = await async_client.actions.with_raw_response.get_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the action. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[GetActionResponse](amazon_fault_injection_simulator/models/get_action_response.py), [GetActionErrorBody](amazon_fault_injection_simulator/errors/get_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetActionResponse](amazon_fault_injection_simulator/models/get_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetActionErrorBody](amazon_fault_injection_simulator/errors/get_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_actions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListActionsResponse, ListActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the available FIS actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.actions.with_raw_response.list_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListActionsErrorBody
```

**Async**

```python
result = await async_client.actions.with_raw_response.list_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListActionsResponse](amazon_fault_injection_simulator/models/list_actions_response.py), [ListActionsErrorBody](amazon_fault_injection_simulator/errors/list_actions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListActionsResponse](amazon_fault_injection_simulator/models/list_actions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListActionsErrorBody](amazon_fault_injection_simulator/errors/list_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ExperimentTemplates

> Source: [ExperimentTemplates](amazon_fault_injection_simulator/apis/experiment_templates.py)

<details>
<summary><code>def create_experiment_template(*, body: ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateExperimentTemplateResponse, CreateExperimentTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an experiment template. An experiment template includes the following components: Targets: A target can be a specific resource in your Amazon Web Services environment, or one or more resources that match criteria that you specify, for example, resources that have specific tags. Actions: The actions to carry out on the target. You can specify multiple actions, the duration of each action, and when to start each action during an experiment. Stop conditions: If a stop condition is triggered while an experiment is running, the experiment is automatically stopped. You can define a stop condition as a CloudWatch alarm. For more information, see experiment templates in the Fault Injection Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiment_templates.with_raw_response.create_experiment_template()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExperimentTemplateErrorBody
```

**Async**

```python
result = await async_client.experiment_templates.with_raw_response.create_experiment_template()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExperimentTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ExperimentTemplatesRequest](amazon_fault_injection_simulator/models/experiment_templates_request.py) \| [ExperimentTemplatesRequestDict](amazon_fault_injection_simulator/models/experiment_templates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[CreateExperimentTemplateResponse](amazon_fault_injection_simulator/models/create_experiment_template_response.py), [CreateExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/create_experiment_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateExperimentTemplateResponse](amazon_fault_injection_simulator/models/create_experiment_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/create_experiment_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_fault_injection_simulator/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_experiment_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteExperimentTemplateResponse, DeleteExperimentTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiment_templates.with_raw_response.delete_experiment_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExperimentTemplateErrorBody
```

**Async**

```python
result = await async_client.experiment_templates.with_raw_response.delete_experiment_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExperimentTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the experiment template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[DeleteExperimentTemplateResponse](amazon_fault_injection_simulator/models/delete_experiment_template_response.py), [DeleteExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/delete_experiment_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteExperimentTemplateResponse](amazon_fault_injection_simulator/models/delete_experiment_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/delete_experiment_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_experiment_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetExperimentTemplateResponse, GetExperimentTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiment_templates.with_raw_response.get_experiment_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExperimentTemplateErrorBody
```

**Async**

```python
result = await async_client.experiment_templates.with_raw_response.get_experiment_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExperimentTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the experiment template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[GetExperimentTemplateResponse](amazon_fault_injection_simulator/models/get_experiment_template_response.py), [GetExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/get_experiment_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetExperimentTemplateResponse](amazon_fault_injection_simulator/models/get_experiment_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/get_experiment_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_experiment_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListExperimentTemplatesResponse, ListExperimentTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your experiment templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiment_templates.with_raw_response.list_experiment_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentTemplatesErrorBody
```

**Async**

```python
result = await async_client.experiment_templates.with_raw_response.list_experiment_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListExperimentTemplatesResponse](amazon_fault_injection_simulator/models/list_experiment_templates_response.py), [ListExperimentTemplatesErrorBody](amazon_fault_injection_simulator/errors/list_experiment_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListExperimentTemplatesResponse](amazon_fault_injection_simulator/models/list_experiment_templates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListExperimentTemplatesErrorBody](amazon_fault_injection_simulator/errors/list_experiment_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_experiment_template(id_: str, *, body: ExperimentTemplatesRequestUpdateExperimentTemplate | ExperimentTemplatesRequestUpdateExperimentTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateExperimentTemplateResponse, UpdateExperimentTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiment_templates.with_raw_response.update_experiment_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExperimentTemplateErrorBody
```

**Async**

```python
result = await async_client.experiment_templates.with_raw_response.update_experiment_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateExperimentTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExperimentTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the experiment template. |
| <code>body</code> | <code>[ExperimentTemplatesRequestUpdateExperimentTemplate](amazon_fault_injection_simulator/models/experiment_templates_request_update_experiment_template.py) \| [ExperimentTemplatesRequestUpdateExperimentTemplateDict](amazon_fault_injection_simulator/models/experiment_templates_request_update_experiment_template.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[UpdateExperimentTemplateResponse](amazon_fault_injection_simulator/models/update_experiment_template_response.py), [UpdateExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/update_experiment_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateExperimentTemplateResponse](amazon_fault_injection_simulator/models/update_experiment_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/update_experiment_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Experiments

> Source: [Experiments](amazon_fault_injection_simulator/apis/experiments.py)

<details>
<summary><code>def get_experiment(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetExperimentResponse, GetExperimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified experiment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiments.with_raw_response.get_experiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExperimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExperimentErrorBody
```

**Async**

```python
result = await async_client.experiments.with_raw_response.get_experiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExperimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExperimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the experiment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[GetExperimentResponse](amazon_fault_injection_simulator/models/get_experiment_response.py), [GetExperimentErrorBody](amazon_fault_injection_simulator/errors/get_experiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetExperimentResponse](amazon_fault_injection_simulator/models/get_experiment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetExperimentErrorBody](amazon_fault_injection_simulator/errors/get_experiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_experiments(*, max_results: int | None = None, next_token: str | None = None, experiment_template_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListExperimentsResponse, ListExperimentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your experiments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiments.with_raw_response.list_experiments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentsErrorBody
```

**Async**

```python
result = await async_client.experiments.with_raw_response.list_experiments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>experiment_template_id</code> | <code>str \| None</code> | The ID of the experiment template.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListExperimentsResponse](amazon_fault_injection_simulator/models/list_experiments_response.py), [ListExperimentsErrorBody](amazon_fault_injection_simulator/errors/list_experiments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListExperimentsResponse](amazon_fault_injection_simulator/models/list_experiments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListExperimentsErrorBody](amazon_fault_injection_simulator/errors/list_experiments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_experiment(*, body: ExperimentsRequest | ExperimentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartExperimentResponse, StartExperimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts running an experiment from the specified experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiments.with_raw_response.start_experiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartExperimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartExperimentErrorBody
```

**Async**

```python
result = await async_client.experiments.with_raw_response.start_experiment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartExperimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartExperimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ExperimentsRequest](amazon_fault_injection_simulator/models/experiments_request.py) \| [ExperimentsRequestDict](amazon_fault_injection_simulator/models/experiments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[StartExperimentResponse](amazon_fault_injection_simulator/models/start_experiment_response.py), [StartExperimentErrorBody](amazon_fault_injection_simulator/errors/start_experiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartExperimentResponse](amazon_fault_injection_simulator/models/start_experiment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartExperimentErrorBody](amazon_fault_injection_simulator/errors/start_experiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_fault_injection_simulator/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_experiment(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopExperimentResponse, StopExperimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the specified experiment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experiments.with_raw_response.stop_experiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopExperimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopExperimentErrorBody
```

**Async**

```python
result = await async_client.experiments.with_raw_response.stop_experiment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopExperimentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopExperimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the experiment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[StopExperimentResponse](amazon_fault_injection_simulator/models/stop_experiment_response.py), [StopExperimentErrorBody](amazon_fault_injection_simulator/errors/stop_experiment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopExperimentResponse](amazon_fault_injection_simulator/models/stop_experiment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopExperimentErrorBody](amazon_fault_injection_simulator/errors/stop_experiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_fault_injection_simulator/apis/operations.py)

<details>
<summary><code>def list_experiment_resolved_targets(experiment_id: str, *, max_results: int | None = None, next_token: str | None = None, target_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListExperimentResolvedTargetsResponse, ListExperimentResolvedTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the resolved targets information of the specified experiment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_experiment_resolved_targets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentResolvedTargetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentResolvedTargetsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_experiment_resolved_targets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentResolvedTargetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentResolvedTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_id</code> | <code>str</code> | The ID of the experiment. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>target_name</code> | <code>str \| None</code> | The name of the target.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListExperimentResolvedTargetsResponse](amazon_fault_injection_simulator/models/list_experiment_resolved_targets_response.py), [ListExperimentResolvedTargetsErrorBody](amazon_fault_injection_simulator/errors/list_experiment_resolved_targets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListExperimentResolvedTargetsResponse](amazon_fault_injection_simulator/models/list_experiment_resolved_targets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListExperimentResolvedTargetsErrorBody](amazon_fault_injection_simulator/errors/list_experiment_resolved_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SafetyLevers

> Source: [SafetyLevers](amazon_fault_injection_simulator/apis/safety_levers.py)

<details>
<summary><code>def get_safety_lever(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSafetyLeverResponse, GetSafetyLeverErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified safety lever.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.safety_levers.with_raw_response.get_safety_lever("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSafetyLeverResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSafetyLeverErrorBody
```

**Async**

```python
result = await async_client.safety_levers.with_raw_response.get_safety_lever("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSafetyLeverResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSafetyLeverErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the safety lever. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[GetSafetyLeverResponse](amazon_fault_injection_simulator/models/get_safety_lever_response.py), [GetSafetyLeverErrorBody](amazon_fault_injection_simulator/errors/get_safety_lever_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSafetyLeverResponse](amazon_fault_injection_simulator/models/get_safety_lever_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSafetyLeverErrorBody](amazon_fault_injection_simulator/errors/get_safety_lever_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_safety_lever_state(id_: str, *, body: SafetyLeversStateRequest | SafetyLeversStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSafetyLeverStateResponse, UpdateSafetyLeverStateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified safety lever state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.safety_levers.with_raw_response.update_safety_lever_state("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSafetyLeverStateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSafetyLeverStateErrorBody
```

**Async**

```python
result = await async_client.safety_levers.with_raw_response.update_safety_lever_state("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSafetyLeverStateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSafetyLeverStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the safety lever. |
| <code>body</code> | <code>[SafetyLeversStateRequest](amazon_fault_injection_simulator/models/safety_levers_state_request.py) \| [SafetyLeversStateRequestDict](amazon_fault_injection_simulator/models/safety_levers_state_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[UpdateSafetyLeverStateResponse](amazon_fault_injection_simulator/models/update_safety_lever_state_response.py), [UpdateSafetyLeverStateErrorBody](amazon_fault_injection_simulator/errors/update_safety_lever_state_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSafetyLeverStateResponse](amazon_fault_injection_simulator/models/update_safety_lever_state_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSafetyLeverStateErrorBody](amazon_fault_injection_simulator/errors/update_safety_lever_state_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_fault_injection_simulator/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tagging

> Source: [Tagging](amazon_fault_injection_simulator/apis/tagging.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tagging.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tagging.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListTagsForResourceResponse](amazon_fault_injection_simulator/models/list_tags_for_resource_response.py), [RawError](amazon_fault_injection_simulator/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_fault_injection_simulator/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies the specified tags to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tagging.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tagging.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>body</code> | <code>[TagsRequest](amazon_fault_injection_simulator/models/tags_request.py) \| [TagsRequestDict](amazon_fault_injection_simulator/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](amazon_fault_injection_simulator/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, *, tag_keys: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tagging.with_raw_response.untag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tagging.with_raw_response.untag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93; \| None</code> | The tag keys to remove.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](amazon_fault_injection_simulator/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## TargetResourceTypes

> Source: [TargetResourceTypes](amazon_fault_injection_simulator/apis/target_resource_types.py)

<details>
<summary><code>def get_target_resource_type(resource_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTargetResourceTypeResponse, GetTargetResourceTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified resource type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_resource_types.with_raw_response.get_target_resource_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTargetResourceTypeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTargetResourceTypeErrorBody
```

**Async**

```python
result = await async_client.target_resource_types.with_raw_response.get_target_resource_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTargetResourceTypeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTargetResourceTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | The resource type. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[GetTargetResourceTypeResponse](amazon_fault_injection_simulator/models/get_target_resource_type_response.py), [GetTargetResourceTypeErrorBody](amazon_fault_injection_simulator/errors/get_target_resource_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTargetResourceTypeResponse](amazon_fault_injection_simulator/models/get_target_resource_type_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTargetResourceTypeErrorBody](amazon_fault_injection_simulator/errors/get_target_resource_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_target_resource_types(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTargetResourceTypesResponse, ListTargetResourceTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the target resource types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_resource_types.with_raw_response.list_target_resource_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetResourceTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetResourceTypesErrorBody
```

**Async**

```python
result = await async_client.target_resource_types.with_raw_response.list_target_resource_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetResourceTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetResourceTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListTargetResourceTypesResponse](amazon_fault_injection_simulator/models/list_target_resource_types_response.py), [ListTargetResourceTypesErrorBody](amazon_fault_injection_simulator/errors/list_target_resource_types_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTargetResourceTypesResponse](amazon_fault_injection_simulator/models/list_target_resource_types_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTargetResourceTypesErrorBody](amazon_fault_injection_simulator/errors/list_target_resource_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Targetaccountconfigurations

> Source: [Targetaccountconfigurations](amazon_fault_injection_simulator/apis/targetaccountconfigurations.py)

<details>
<summary><code>def create_target_account_configuration(experiment_template_id: str, account_id: str, *, body: ExperimentTemplatesTargetAccountConfigurationsRequest | ExperimentTemplatesTargetAccountConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateTargetAccountConfigurationResponse, CreateTargetAccountConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a target account configuration for the experiment template. A target account configuration is required when accountTargeting of experimentOptions is set to multi-account. For more information, see experiment options in the Fault Injection Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targetaccountconfigurations.with_raw_response.create_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTargetAccountConfigurationErrorBody
```

**Async**

```python
result = await async_client.targetaccountconfigurations.with_raw_response.create_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTargetAccountConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_template_id</code> | <code>str</code> | The experiment template ID. |
| <code>account_id</code> | <code>str</code> | The Amazon Web Services account ID of the target account. |
| <code>body</code> | <code>[ExperimentTemplatesTargetAccountConfigurationsRequest](amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request.py) \| [ExperimentTemplatesTargetAccountConfigurationsRequestDict](amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[CreateTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/create_target_account_configuration_response.py), [CreateTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/create_target_account_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/create_target_account_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/create_target_account_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_fault_injection_simulator/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_fault_injection_simulator/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_target_account_configuration(experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteTargetAccountConfigurationResponse, DeleteTargetAccountConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified target account configuration of the experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targetaccountconfigurations.with_raw_response.delete_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTargetAccountConfigurationErrorBody
```

**Async**

```python
result = await async_client.targetaccountconfigurations.with_raw_response.delete_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTargetAccountConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_template_id</code> | <code>str</code> | The ID of the experiment template. |
| <code>account_id</code> | <code>str</code> | The Amazon Web Services account ID of the target account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[DeleteTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/delete_target_account_configuration_response.py), [DeleteTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/delete_target_account_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/delete_target_account_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/delete_target_account_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_experiment_target_account_configuration(experiment_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetExperimentTargetAccountConfigurationResponse, GetExperimentTargetAccountConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified target account configuration of the experiment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targetaccountconfigurations.with_raw_response.get_experiment_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExperimentTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExperimentTargetAccountConfigurationErrorBody
```

**Async**

```python
result = await async_client.targetaccountconfigurations.with_raw_response.get_experiment_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExperimentTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExperimentTargetAccountConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_id</code> | <code>str</code> | The ID of the experiment. |
| <code>account_id</code> | <code>str</code> | The Amazon Web Services account ID of the target account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[GetExperimentTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/get_experiment_target_account_configuration_response.py), [GetExperimentTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/get_experiment_target_account_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetExperimentTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/get_experiment_target_account_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetExperimentTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/get_experiment_target_account_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_target_account_configuration(experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTargetAccountConfigurationResponse, GetTargetAccountConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified target account configuration of the experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targetaccountconfigurations.with_raw_response.get_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTargetAccountConfigurationErrorBody
```

**Async**

```python
result = await async_client.targetaccountconfigurations.with_raw_response.get_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTargetAccountConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_template_id</code> | <code>str</code> | The ID of the experiment template. |
| <code>account_id</code> | <code>str</code> | The Amazon Web Services account ID of the target account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[GetTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/get_target_account_configuration_response.py), [GetTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/get_target_account_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/get_target_account_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/get_target_account_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_experiment_target_account_configurations(experiment_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListExperimentTargetAccountConfigurationsResponse, ListExperimentTargetAccountConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the target account configurations of the specified experiment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targetaccountconfigurations.with_raw_response.list_experiment_target_account_configurations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentTargetAccountConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentTargetAccountConfigurationsErrorBody
```

**Async**

```python
result = await async_client.targetaccountconfigurations.with_raw_response.list_experiment_target_account_configurations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExperimentTargetAccountConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperimentTargetAccountConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_id</code> | <code>str</code> | The ID of the experiment. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListExperimentTargetAccountConfigurationsResponse](amazon_fault_injection_simulator/models/list_experiment_target_account_configurations_response.py), [ListExperimentTargetAccountConfigurationsErrorBody](amazon_fault_injection_simulator/errors/list_experiment_target_account_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListExperimentTargetAccountConfigurationsResponse](amazon_fault_injection_simulator/models/list_experiment_target_account_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListExperimentTargetAccountConfigurationsErrorBody](amazon_fault_injection_simulator/errors/list_experiment_target_account_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_target_account_configurations(experiment_template_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTargetAccountConfigurationsResponse, ListTargetAccountConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the target account configurations of the specified experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targetaccountconfigurations.with_raw_response.list_target_account_configurations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetAccountConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetAccountConfigurationsErrorBody
```

**Async**

```python
result = await async_client.targetaccountconfigurations.with_raw_response.list_target_account_configurations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetAccountConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetAccountConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_template_id</code> | <code>str</code> | The ID of the experiment template. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[ListTargetAccountConfigurationsResponse](amazon_fault_injection_simulator/models/list_target_account_configurations_response.py), [ListTargetAccountConfigurationsErrorBody](amazon_fault_injection_simulator/errors/list_target_account_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTargetAccountConfigurationsResponse](amazon_fault_injection_simulator/models/list_target_account_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTargetAccountConfigurationsErrorBody](amazon_fault_injection_simulator/errors/list_target_account_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_target_account_configuration(experiment_template_id: str, account_id: str, *, body: ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateTargetAccountConfigurationResponse, UpdateTargetAccountConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the target account configuration for the specified experiment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targetaccountconfigurations.with_raw_response.update_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTargetAccountConfigurationErrorBody
```

**Async**

```python
result = await async_client.targetaccountconfigurations.with_raw_response.update_target_account_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateTargetAccountConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTargetAccountConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>experiment_template_id</code> | <code>str</code> | The ID of the experiment template. |
| <code>account_id</code> | <code>str</code> | The Amazon Web Services account ID of the target account. |
| <code>body</code> | <code>[ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration](amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request_update_target_account_configuration.py) \| [ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict](amazon_fault_injection_simulator/models/experiment_templates_target_account_configurations_request_update_target_account_configuration.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fault_injection_simulator/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fault_injection_simulator/core/results.py)&#91;[UpdateTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/update_target_account_configuration_response.py), [UpdateTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/update_target_account_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/update_target_account_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/update_target_account_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_fault_injection_simulator/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_fault_injection_simulator/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_fault_injection_simulator/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

