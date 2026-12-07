# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonFaultInjectionSimulatorClient](amazon_fault_injection_simulator/client.py)

## Actions

> Source: [Actions](amazon_fault_injection_simulator/apis/actions.py)

<details>
<summary><code>def get_action(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetActionResponse</code></summary>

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
try:
    response = client.actions.get_action("some example string")
    # TODO: Handle 'response' of type GetActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetActionErrorBody
```

**Async**

```python
try:
    response = await async_client.actions.get_action("some example string")
    # TODO: Handle 'response' of type GetActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetActionErrorBody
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

**OnSuccess**: <code>[GetActionResponse](amazon_fault_injection_simulator/models/get_action_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[GetActionErrorBody](amazon_fault_injection_simulator/errors/get_action_error.py)&#93;</code>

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
<summary><code>def list_actions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListActionsResponse</code></summary>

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
try:
    response = client.actions.list_actions()
    # TODO: Handle 'response' of type ListActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListActionsErrorBody
```

**Async**

```python
try:
    response = await async_client.actions.list_actions()
    # TODO: Handle 'response' of type ListActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListActionsErrorBody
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

**OnSuccess**: <code>[ListActionsResponse](amazon_fault_injection_simulator/models/list_actions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[ListActionsErrorBody](amazon_fault_injection_simulator/errors/list_actions_error.py)&#93;</code>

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
<summary><code>def create_experiment_template(*, body: ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateExperimentTemplateResponse</code></summary>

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
try:
    response = client.experiment_templates.create_experiment_template()
    # TODO: Handle 'response' of type CreateExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateExperimentTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.experiment_templates.create_experiment_template()
    # TODO: Handle 'response' of type CreateExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateExperimentTemplateErrorBody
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

**OnSuccess**: <code>[CreateExperimentTemplateResponse](amazon_fault_injection_simulator/models/create_experiment_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[CreateExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/create_experiment_template_error.py)&#93;</code>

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
<summary><code>def delete_experiment_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteExperimentTemplateResponse</code></summary>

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
try:
    response = client.experiment_templates.delete_experiment_template("some example string")
    # TODO: Handle 'response' of type DeleteExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteExperimentTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.experiment_templates.delete_experiment_template("some example string")
    # TODO: Handle 'response' of type DeleteExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteExperimentTemplateErrorBody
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

**OnSuccess**: <code>[DeleteExperimentTemplateResponse](amazon_fault_injection_simulator/models/delete_experiment_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[DeleteExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/delete_experiment_template_error.py)&#93;</code>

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
<summary><code>def get_experiment_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetExperimentTemplateResponse</code></summary>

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
try:
    response = client.experiment_templates.get_experiment_template("some example string")
    # TODO: Handle 'response' of type GetExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExperimentTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.experiment_templates.get_experiment_template("some example string")
    # TODO: Handle 'response' of type GetExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExperimentTemplateErrorBody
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

**OnSuccess**: <code>[GetExperimentTemplateResponse](amazon_fault_injection_simulator/models/get_experiment_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[GetExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/get_experiment_template_error.py)&#93;</code>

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
<summary><code>def list_experiment_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListExperimentTemplatesResponse</code></summary>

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
try:
    response = client.experiment_templates.list_experiment_templates()
    # TODO: Handle 'response' of type ListExperimentTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.experiment_templates.list_experiment_templates()
    # TODO: Handle 'response' of type ListExperimentTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentTemplatesErrorBody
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

**OnSuccess**: <code>[ListExperimentTemplatesResponse](amazon_fault_injection_simulator/models/list_experiment_templates_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[ListExperimentTemplatesErrorBody](amazon_fault_injection_simulator/errors/list_experiment_templates_error.py)&#93;</code>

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
<summary><code>def update_experiment_template(id_: str, *, body: ExperimentTemplatesRequestUpdateExperimentTemplate | ExperimentTemplatesRequestUpdateExperimentTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateExperimentTemplateResponse</code></summary>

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
try:
    response = client.experiment_templates.update_experiment_template("some example string")
    # TODO: Handle 'response' of type UpdateExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateExperimentTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.experiment_templates.update_experiment_template("some example string")
    # TODO: Handle 'response' of type UpdateExperimentTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateExperimentTemplateErrorBody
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

**OnSuccess**: <code>[UpdateExperimentTemplateResponse](amazon_fault_injection_simulator/models/update_experiment_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[UpdateExperimentTemplateErrorBody](amazon_fault_injection_simulator/errors/update_experiment_template_error.py)&#93;</code>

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
<summary><code>def get_experiment(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetExperimentResponse</code></summary>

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
try:
    response = client.experiments.get_experiment("some example string")
    # TODO: Handle 'response' of type GetExperimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExperimentErrorBody
```

**Async**

```python
try:
    response = await async_client.experiments.get_experiment("some example string")
    # TODO: Handle 'response' of type GetExperimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExperimentErrorBody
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

**OnSuccess**: <code>[GetExperimentResponse](amazon_fault_injection_simulator/models/get_experiment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[GetExperimentErrorBody](amazon_fault_injection_simulator/errors/get_experiment_error.py)&#93;</code>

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
<summary><code>def list_experiments(*, max_results: int | None = None, next_token: str | None = None, experiment_template_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListExperimentsResponse</code></summary>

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
try:
    response = client.experiments.list_experiments()
    # TODO: Handle 'response' of type ListExperimentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentsErrorBody
```

**Async**

```python
try:
    response = await async_client.experiments.list_experiments()
    # TODO: Handle 'response' of type ListExperimentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentsErrorBody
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

**OnSuccess**: <code>[ListExperimentsResponse](amazon_fault_injection_simulator/models/list_experiments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[ListExperimentsErrorBody](amazon_fault_injection_simulator/errors/list_experiments_error.py)&#93;</code>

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
<summary><code>def start_experiment(*, body: ExperimentsRequest | ExperimentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartExperimentResponse</code></summary>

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
try:
    response = client.experiments.start_experiment()
    # TODO: Handle 'response' of type StartExperimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartExperimentErrorBody
```

**Async**

```python
try:
    response = await async_client.experiments.start_experiment()
    # TODO: Handle 'response' of type StartExperimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartExperimentErrorBody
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

**OnSuccess**: <code>[StartExperimentResponse](amazon_fault_injection_simulator/models/start_experiment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[StartExperimentErrorBody](amazon_fault_injection_simulator/errors/start_experiment_error.py)&#93;</code>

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
<summary><code>def stop_experiment(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> StopExperimentResponse</code></summary>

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
try:
    response = client.experiments.stop_experiment("some example string")
    # TODO: Handle 'response' of type StopExperimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopExperimentErrorBody
```

**Async**

```python
try:
    response = await async_client.experiments.stop_experiment("some example string")
    # TODO: Handle 'response' of type StopExperimentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopExperimentErrorBody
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

**OnSuccess**: <code>[StopExperimentResponse](amazon_fault_injection_simulator/models/stop_experiment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[StopExperimentErrorBody](amazon_fault_injection_simulator/errors/stop_experiment_error.py)&#93;</code>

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
<summary><code>def list_experiment_resolved_targets(experiment_id: str, *, max_results: int | None = None, next_token: str | None = None, target_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListExperimentResolvedTargetsResponse</code></summary>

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
try:
    response = client.operations.list_experiment_resolved_targets("some example string")
    # TODO: Handle 'response' of type ListExperimentResolvedTargetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentResolvedTargetsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_experiment_resolved_targets("some example string")
    # TODO: Handle 'response' of type ListExperimentResolvedTargetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentResolvedTargetsErrorBody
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

**OnSuccess**: <code>[ListExperimentResolvedTargetsResponse](amazon_fault_injection_simulator/models/list_experiment_resolved_targets_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[ListExperimentResolvedTargetsErrorBody](amazon_fault_injection_simulator/errors/list_experiment_resolved_targets_error.py)&#93;</code>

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
<summary><code>def get_safety_lever(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSafetyLeverResponse</code></summary>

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
try:
    response = client.safety_levers.get_safety_lever("some example string")
    # TODO: Handle 'response' of type GetSafetyLeverResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSafetyLeverErrorBody
```

**Async**

```python
try:
    response = await async_client.safety_levers.get_safety_lever("some example string")
    # TODO: Handle 'response' of type GetSafetyLeverResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSafetyLeverErrorBody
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

**OnSuccess**: <code>[GetSafetyLeverResponse](amazon_fault_injection_simulator/models/get_safety_lever_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[GetSafetyLeverErrorBody](amazon_fault_injection_simulator/errors/get_safety_lever_error.py)&#93;</code>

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
<summary><code>def update_safety_lever_state(id_: str, *, body: SafetyLeversStateRequest | SafetyLeversStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateSafetyLeverStateResponse</code></summary>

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
try:
    response = client.safety_levers.update_safety_lever_state("some example string")
    # TODO: Handle 'response' of type UpdateSafetyLeverStateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSafetyLeverStateErrorBody
```

**Async**

```python
try:
    response = await async_client.safety_levers.update_safety_lever_state("some example string")
    # TODO: Handle 'response' of type UpdateSafetyLeverStateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSafetyLeverStateErrorBody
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

**OnSuccess**: <code>[UpdateSafetyLeverStateResponse](amazon_fault_injection_simulator/models/update_safety_lever_state_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[UpdateSafetyLeverStateErrorBody](amazon_fault_injection_simulator/errors/update_safety_lever_state_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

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
try:
    response = client.tagging.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tagging.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_fault_injection_simulator/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[RawError](amazon_fault_injection_simulator/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tagging.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tagging.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[RawError](amazon_fault_injection_simulator/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, *, tag_keys: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tagging.untag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tagging.untag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[RawError](amazon_fault_injection_simulator/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## TargetResourceTypes

> Source: [TargetResourceTypes](amazon_fault_injection_simulator/apis/target_resource_types.py)

<details>
<summary><code>def get_target_resource_type(resource_type: str, *, request_options: RequestOptionsOrDict | None = None) -> GetTargetResourceTypeResponse</code></summary>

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
try:
    response = client.target_resource_types.get_target_resource_type("some example string")
    # TODO: Handle 'response' of type GetTargetResourceTypeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTargetResourceTypeErrorBody
```

**Async**

```python
try:
    response = await async_client.target_resource_types.get_target_resource_type("some example string")
    # TODO: Handle 'response' of type GetTargetResourceTypeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTargetResourceTypeErrorBody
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

**OnSuccess**: <code>[GetTargetResourceTypeResponse](amazon_fault_injection_simulator/models/get_target_resource_type_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[GetTargetResourceTypeErrorBody](amazon_fault_injection_simulator/errors/get_target_resource_type_error.py)&#93;</code>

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
<summary><code>def list_target_resource_types(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListTargetResourceTypesResponse</code></summary>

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
try:
    response = client.target_resource_types.list_target_resource_types()
    # TODO: Handle 'response' of type ListTargetResourceTypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTargetResourceTypesErrorBody
```

**Async**

```python
try:
    response = await async_client.target_resource_types.list_target_resource_types()
    # TODO: Handle 'response' of type ListTargetResourceTypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTargetResourceTypesErrorBody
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

**OnSuccess**: <code>[ListTargetResourceTypesResponse](amazon_fault_injection_simulator/models/list_target_resource_types_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[ListTargetResourceTypesErrorBody](amazon_fault_injection_simulator/errors/list_target_resource_types_error.py)&#93;</code>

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
<summary><code>def create_target_account_configuration(experiment_template_id: str, account_id: str, *, body: ExperimentTemplatesTargetAccountConfigurationsRequest | ExperimentTemplatesTargetAccountConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateTargetAccountConfigurationResponse</code></summary>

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
try:
    response = client.targetaccountconfigurations.create_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type CreateTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTargetAccountConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.targetaccountconfigurations.create_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type CreateTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTargetAccountConfigurationErrorBody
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

**OnSuccess**: <code>[CreateTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/create_target_account_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[CreateTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/create_target_account_configuration_error.py)&#93;</code>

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
<summary><code>def delete_target_account_configuration(experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteTargetAccountConfigurationResponse</code></summary>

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
try:
    response = client.targetaccountconfigurations.delete_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeleteTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTargetAccountConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.targetaccountconfigurations.delete_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeleteTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTargetAccountConfigurationErrorBody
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

**OnSuccess**: <code>[DeleteTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/delete_target_account_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[DeleteTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/delete_target_account_configuration_error.py)&#93;</code>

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
<summary><code>def get_experiment_target_account_configuration(experiment_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetExperimentTargetAccountConfigurationResponse</code></summary>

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
try:
    response = client.targetaccountconfigurations.get_experiment_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetExperimentTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExperimentTargetAccountConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.targetaccountconfigurations.get_experiment_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetExperimentTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExperimentTargetAccountConfigurationErrorBody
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

**OnSuccess**: <code>[GetExperimentTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/get_experiment_target_account_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[GetExperimentTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/get_experiment_target_account_configuration_error.py)&#93;</code>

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
<summary><code>def get_target_account_configuration(experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetTargetAccountConfigurationResponse</code></summary>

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
try:
    response = client.targetaccountconfigurations.get_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTargetAccountConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.targetaccountconfigurations.get_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTargetAccountConfigurationErrorBody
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

**OnSuccess**: <code>[GetTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/get_target_account_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[GetTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/get_target_account_configuration_error.py)&#93;</code>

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
<summary><code>def list_experiment_target_account_configurations(experiment_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListExperimentTargetAccountConfigurationsResponse</code></summary>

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
try:
    response = client.targetaccountconfigurations.list_experiment_target_account_configurations("some example string")
    # TODO: Handle 'response' of type ListExperimentTargetAccountConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentTargetAccountConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.targetaccountconfigurations.list_experiment_target_account_configurations(
        "some example string"
    )
    # TODO: Handle 'response' of type ListExperimentTargetAccountConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExperimentTargetAccountConfigurationsErrorBody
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

**OnSuccess**: <code>[ListExperimentTargetAccountConfigurationsResponse](amazon_fault_injection_simulator/models/list_experiment_target_account_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[ListExperimentTargetAccountConfigurationsErrorBody](amazon_fault_injection_simulator/errors/list_experiment_target_account_configurations_error.py)&#93;</code>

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
<summary><code>def list_target_account_configurations(experiment_template_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListTargetAccountConfigurationsResponse</code></summary>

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
try:
    response = client.targetaccountconfigurations.list_target_account_configurations("some example string")
    # TODO: Handle 'response' of type ListTargetAccountConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTargetAccountConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.targetaccountconfigurations.list_target_account_configurations("some example string")
    # TODO: Handle 'response' of type ListTargetAccountConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTargetAccountConfigurationsErrorBody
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

**OnSuccess**: <code>[ListTargetAccountConfigurationsResponse](amazon_fault_injection_simulator/models/list_target_account_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[ListTargetAccountConfigurationsErrorBody](amazon_fault_injection_simulator/errors/list_target_account_configurations_error.py)&#93;</code>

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
<summary><code>def update_target_account_configuration(experiment_template_id: str, account_id: str, *, body: ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateTargetAccountConfigurationResponse</code></summary>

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
try:
    response = client.targetaccountconfigurations.update_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTargetAccountConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.targetaccountconfigurations.update_target_account_configuration(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateTargetAccountConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTargetAccountConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateTargetAccountConfigurationResponse](amazon_fault_injection_simulator/models/update_target_account_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_fault_injection_simulator/core/exceptions.py)&#91;[UpdateTargetAccountConfigurationErrorBody](amazon_fault_injection_simulator/errors/update_target_account_configuration_error.py)&#93;</code>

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

