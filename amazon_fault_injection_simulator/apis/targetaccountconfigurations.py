from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_target_account_configuration_error import (
    CreateTargetAccountConfigurationErrorBody,
    create_target_account_configuration_error_mapper,
)
from ..errors.delete_target_account_configuration_error import (
    DeleteTargetAccountConfigurationErrorBody,
    delete_target_account_configuration_error_mapper,
)
from ..errors.get_experiment_target_account_configuration_error import (
    GetExperimentTargetAccountConfigurationErrorBody,
    get_experiment_target_account_configuration_error_mapper,
)
from ..errors.get_target_account_configuration_error import (
    GetTargetAccountConfigurationErrorBody,
    get_target_account_configuration_error_mapper,
)
from ..errors.list_experiment_target_account_configurations_error import (
    ListExperimentTargetAccountConfigurationsErrorBody,
    list_experiment_target_account_configurations_error_mapper,
)
from ..errors.list_target_account_configurations_error import (
    ListTargetAccountConfigurationsErrorBody,
    list_target_account_configurations_error_mapper,
)
from ..errors.update_target_account_configuration_error import (
    UpdateTargetAccountConfigurationErrorBody,
    update_target_account_configuration_error_mapper,
)
from ..models.create_target_account_configuration_response import CreateTargetAccountConfigurationResponse
from ..models.delete_target_account_configuration_response import DeleteTargetAccountConfigurationResponse
from ..models.experiment_templates_target_account_configurations_request import (
    ExperimentTemplatesTargetAccountConfigurationsRequest,
    ExperimentTemplatesTargetAccountConfigurationsRequestDict,
)
from ..models.experiment_templates_target_account_configurations_request_update_target_account_configuration import (
    ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration,
    ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict,
)
from ..models.get_experiment_target_account_configuration_response import (
    GetExperimentTargetAccountConfigurationResponse,
)
from ..models.get_target_account_configuration_response import GetTargetAccountConfigurationResponse
from ..models.list_experiment_target_account_configurations_response import (
    ListExperimentTargetAccountConfigurationsResponse,
)
from ..models.list_target_account_configurations_response import ListTargetAccountConfigurationsResponse
from ..models.update_target_account_configuration_response import UpdateTargetAccountConfigurationResponse
from ..server.server import Server


class Targetaccountconfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TargetaccountconfigurationsWithRawResponse(client, server, auth)

    def create_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequest
            | ExperimentTemplatesTargetAccountConfigurationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTargetAccountConfigurationResponse:
        """Creates a target account configuration for the experiment template. A target account configuration is
        required when accountTargeting of experimentOptions is set to multi-account. For more information, see
        experiment options in the Fault Injection Service User Guide.

        Args:
            experiment_template_id: The experiment template ID.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException |
                ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.create_target_account_configuration(
                experiment_template_id, account_id, body=body, request_options=request_options
            ),
        )

    def delete_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteTargetAccountConfigurationResponse:
        """Deletes the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_target_account_configuration(
                experiment_template_id, account_id, request_options=request_options
            ),
        )

    def get_experiment_target_account_configuration(
        self, experiment_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetExperimentTargetAccountConfigurationResponse:
        """Gets information about the specified target account configuration of the experiment.

        Args:
            experiment_id: The ID of the experiment.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.get_experiment_target_account_configuration(
                experiment_id, account_id, request_options=request_options
            ),
        )

    def get_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTargetAccountConfigurationResponse:
        """Gets information about the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.get_target_account_configuration(
                experiment_template_id, account_id, request_options=request_options
            ),
        )

    def list_experiment_target_account_configurations(
        self, experiment_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListExperimentTargetAccountConfigurationsResponse:
        """Lists the target account configurations of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.list_experiment_target_account_configurations(
                experiment_id, next_token=next_token, request_options=request_options
            ),
        )

    def list_target_account_configurations(
        self,
        experiment_template_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTargetAccountConfigurationsResponse:
        """Lists the target account configurations of the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.list_target_account_configurations(
                experiment_template_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration
            | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateTargetAccountConfigurationResponse:
        """Updates the target account configuration for the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.update_target_account_configuration(
                experiment_template_id, account_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TargetaccountconfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncTargetaccountconfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTargetaccountconfigurationsWithRawResponse(client, server, auth)

    async def create_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequest
            | ExperimentTemplatesTargetAccountConfigurationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTargetAccountConfigurationResponse:
        """Creates a target account configuration for the experiment template. A target account configuration is
        required when accountTargeting of experimentOptions is set to multi-account. For more information, see
        experiment options in the Fault Injection Service User Guide.

        Args:
            experiment_template_id: The experiment template ID.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException |
                ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_target_account_configuration(
                experiment_template_id, account_id, body=body, request_options=request_options
            ),
        )

    async def delete_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteTargetAccountConfigurationResponse:
        """Deletes the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_target_account_configuration(
                experiment_template_id, account_id, request_options=request_options
            ),
        )

    async def get_experiment_target_account_configuration(
        self, experiment_id: str, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetExperimentTargetAccountConfigurationResponse:
        """Gets information about the specified target account configuration of the experiment.

        Args:
            experiment_id: The ID of the experiment.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_experiment_target_account_configuration(
                experiment_id, account_id, request_options=request_options
            ),
        )

    async def get_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTargetAccountConfigurationResponse:
        """Gets information about the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_target_account_configuration(
                experiment_template_id, account_id, request_options=request_options
            ),
        )

    async def list_experiment_target_account_configurations(
        self,
        experiment_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExperimentTargetAccountConfigurationsResponse:
        """Lists the target account configurations of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_experiment_target_account_configurations(
                experiment_id, next_token=next_token, request_options=request_options
            ),
        )

    async def list_target_account_configurations(
        self,
        experiment_template_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTargetAccountConfigurationsResponse:
        """Lists the target account configurations of the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_target_account_configurations(
                experiment_template_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration
            | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateTargetAccountConfigurationResponse:
        """Updates the target account configuration for the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_target_account_configuration(
                experiment_template_id, account_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTargetaccountconfigurationsWithRawResponse:
        return self._with_raw_response


class TargetaccountconfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequest
            | ExperimentTemplatesTargetAccountConfigurationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTargetAccountConfigurationResponse, CreateTargetAccountConfigurationErrorBody]:
        """Creates a target account configuration for the experiment template. A target account configuration is
        required when accountTargeting of experimentOptions is set to multi-account. For more information, see
        experiment options in the Fault Injection Service User Guide.

        Args:
            experiment_template_id: The experiment template ID.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExperimentTemplatesTargetAccountConfigurationsRequest
                    | ExperimentTemplatesTargetAccountConfigurationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTargetAccountConfigurationResponse],
            error_mapper=create_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteTargetAccountConfigurationResponse, DeleteTargetAccountConfigurationErrorBody]:
        """Deletes the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteTargetAccountConfigurationResponse],
            error_mapper=delete_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    def get_experiment_target_account_configuration(
        self, experiment_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetExperimentTargetAccountConfigurationResponse, GetExperimentTargetAccountConfigurationErrorBody]:
        """Gets information about the specified target account configuration of the experiment.

        Args:
            experiment_id: The ID of the experiment.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{experimentId}/targetAccountConfigurations/{accountId}"),
            path_params=[param[str]("experimentId", experiment_id), param[str]("accountId", account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetExperimentTargetAccountConfigurationResponse],
            error_mapper=get_experiment_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    def get_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTargetAccountConfigurationResponse, GetTargetAccountConfigurationErrorBody]:
        """Gets information about the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTargetAccountConfigurationResponse],
            error_mapper=get_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    def list_experiment_target_account_configurations(
        self, experiment_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ListExperimentTargetAccountConfigurationsResponse, ListExperimentTargetAccountConfigurationsErrorBody
    ]:
        """Lists the target account configurations of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{experimentId}/targetAccountConfigurations"),
            path_params=[param[str]("experimentId", experiment_id)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExperimentTargetAccountConfigurationsResponse],
            error_mapper=list_experiment_target_account_configurations_error_mapper,
            request_options=request_options,
        )

    def list_target_account_configurations(
        self,
        experiment_template_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTargetAccountConfigurationsResponse, ListTargetAccountConfigurationsErrorBody]:
        """Lists the target account configurations of the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations"
            ),
            path_params=[param[str]("experimentTemplateId", experiment_template_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTargetAccountConfigurationsResponse],
            error_mapper=list_target_account_configurations_error_mapper,
            request_options=request_options,
        )

    def update_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration
            | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateTargetAccountConfigurationResponse, UpdateTargetAccountConfigurationErrorBody]:
        """Updates the target account configuration for the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration
                    | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateTargetAccountConfigurationResponse],
            error_mapper=update_target_account_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncTargetaccountconfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequest
            | ExperimentTemplatesTargetAccountConfigurationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTargetAccountConfigurationResponse, CreateTargetAccountConfigurationErrorBody]:
        """Creates a target account configuration for the experiment template. A target account configuration is
        required when accountTargeting of experimentOptions is set to multi-account. For more information, see
        experiment options in the Fault Injection Service User Guide.

        Args:
            experiment_template_id: The experiment template ID.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExperimentTemplatesTargetAccountConfigurationsRequest
                    | ExperimentTemplatesTargetAccountConfigurationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTargetAccountConfigurationResponse],
            error_mapper=create_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteTargetAccountConfigurationResponse, DeleteTargetAccountConfigurationErrorBody]:
        """Deletes the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteTargetAccountConfigurationResponse],
            error_mapper=delete_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_experiment_target_account_configuration(
        self, experiment_id: str, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetExperimentTargetAccountConfigurationResponse, GetExperimentTargetAccountConfigurationErrorBody]:
        """Gets information about the specified target account configuration of the experiment.

        Args:
            experiment_id: The ID of the experiment.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{experimentId}/targetAccountConfigurations/{accountId}"),
            path_params=[param[str]("experimentId", experiment_id), param[str]("accountId", account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetExperimentTargetAccountConfigurationResponse],
            error_mapper=get_experiment_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_target_account_configuration(
        self, experiment_template_id: str, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTargetAccountConfigurationResponse, GetTargetAccountConfigurationErrorBody]:
        """Gets information about the specified target account configuration of the experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTargetAccountConfigurationResponse],
            error_mapper=get_target_account_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_experiment_target_account_configurations(
        self,
        experiment_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListExperimentTargetAccountConfigurationsResponse, ListExperimentTargetAccountConfigurationsErrorBody
    ]:
        """Lists the target account configurations of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{experimentId}/targetAccountConfigurations"),
            path_params=[param[str]("experimentId", experiment_id)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExperimentTargetAccountConfigurationsResponse],
            error_mapper=list_experiment_target_account_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_target_account_configurations(
        self,
        experiment_template_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTargetAccountConfigurationsResponse, ListTargetAccountConfigurationsErrorBody]:
        """Lists the target account configurations of the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations"
            ),
            path_params=[param[str]("experimentTemplateId", experiment_template_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTargetAccountConfigurationsResponse],
            error_mapper=list_target_account_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_target_account_configuration(
        self,
        experiment_template_id: str,
        account_id: str,
        *,
        body: (
            ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration
            | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateTargetAccountConfigurationResponse, UpdateTargetAccountConfigurationErrorBody]:
        """Updates the target account configuration for the specified experiment template.

        Args:
            experiment_template_id: The ID of the experiment template.
            account_id: The Amazon Web Services account ID of the target account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}"
            ),
            path_params=[
                param[str]("experimentTemplateId", experiment_template_id),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfiguration
                    | ExperimentTemplatesTargetAccountConfigurationsRequestUpdateTargetAccountConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateTargetAccountConfigurationResponse],
            error_mapper=update_target_account_configuration_error_mapper,
            request_options=request_options,
        )
