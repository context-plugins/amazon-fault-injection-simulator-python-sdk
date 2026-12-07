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
from ..errors.create_experiment_template_error import (
    CreateExperimentTemplateErrorBody,
    create_experiment_template_error_mapper,
)
from ..errors.delete_experiment_template_error import (
    DeleteExperimentTemplateErrorBody,
    delete_experiment_template_error_mapper,
)
from ..errors.get_experiment_template_error import GetExperimentTemplateErrorBody, get_experiment_template_error_mapper
from ..errors.list_experiment_templates_error import (
    ListExperimentTemplatesErrorBody,
    list_experiment_templates_error_mapper,
)
from ..errors.update_experiment_template_error import (
    UpdateExperimentTemplateErrorBody,
    update_experiment_template_error_mapper,
)
from ..models.create_experiment_template_response import CreateExperimentTemplateResponse
from ..models.delete_experiment_template_response import DeleteExperimentTemplateResponse
from ..models.experiment_templates_request import ExperimentTemplatesRequest, ExperimentTemplatesRequestDict
from ..models.experiment_templates_request_update_experiment_template import (
    ExperimentTemplatesRequestUpdateExperimentTemplate,
    ExperimentTemplatesRequestUpdateExperimentTemplateDict,
)
from ..models.get_experiment_template_response import GetExperimentTemplateResponse
from ..models.list_experiment_templates_response import ListExperimentTemplatesResponse
from ..models.update_experiment_template_response import UpdateExperimentTemplateResponse
from ..server.server import Server


class ExperimentTemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExperimentTemplatesWithRawResponse(client, server, auth)

    def create_experiment_template(
        self,
        *,
        body: ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateExperimentTemplateResponse:
        """Creates an experiment template. An experiment template includes the following components: Targets: A target
        can be a specific resource in your Amazon Web Services environment, or one or more resources that match criteria
        that you specify, for example, resources that have specific tags. Actions: The actions to carry out on the
        target. You can specify multiple actions, the duration of each action, and when to start each action during an
        experiment. Stop conditions: If a stop condition is triggered while an experiment is running, the experiment is
        automatically stopped. You can define a stop condition as a CloudWatch alarm. For more information, see
        experiment templates in the Fault Injection Service User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException |
                ConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_experiment_template(body=body, request_options=request_options))

    def delete_experiment_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteExperimentTemplateResponse:
        """Deletes the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_experiment_template(id_, request_options=request_options))

    def get_experiment_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetExperimentTemplateResponse:
        """Gets information about the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_experiment_template(id_, request_options=request_options))

    def list_experiment_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExperimentTemplatesResponse:
        """Lists your experiment templates.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_experiment_templates(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_experiment_template(
        self,
        id_: str,
        *,
        body: (
            ExperimentTemplatesRequestUpdateExperimentTemplate
            | ExperimentTemplatesRequestUpdateExperimentTemplateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateExperimentTemplateResponse:
        """Updates the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.update_experiment_template(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ExperimentTemplatesWithRawResponse:
        return self._with_raw_response


class AsyncExperimentTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExperimentTemplatesWithRawResponse(client, server, auth)

    async def create_experiment_template(
        self,
        *,
        body: ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateExperimentTemplateResponse:
        """Creates an experiment template. An experiment template includes the following components: Targets: A target
        can be a specific resource in your Amazon Web Services environment, or one or more resources that match criteria
        that you specify, for example, resources that have specific tags. Actions: The actions to carry out on the
        target. You can specify multiple actions, the duration of each action, and when to start each action during an
        experiment. Stop conditions: If a stop condition is triggered while an experiment is running, the experiment is
        automatically stopped. You can define a stop condition as a CloudWatch alarm. For more information, see
        experiment templates in the Fault Injection Service User Guide.

        Args:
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
            await self._with_raw_response.create_experiment_template(body=body, request_options=request_options)
        )

    async def delete_experiment_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteExperimentTemplateResponse:
        """Deletes the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.delete_experiment_template(id_, request_options=request_options))

    async def get_experiment_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetExperimentTemplateResponse:
        """Gets information about the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_experiment_template(id_, request_options=request_options))

    async def list_experiment_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExperimentTemplatesResponse:
        """Lists your experiment templates.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_experiment_templates(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_experiment_template(
        self,
        id_: str,
        *,
        body: (
            ExperimentTemplatesRequestUpdateExperimentTemplate
            | ExperimentTemplatesRequestUpdateExperimentTemplateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateExperimentTemplateResponse:
        """Updates the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_experiment_template(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncExperimentTemplatesWithRawResponse:
        return self._with_raw_response


class ExperimentTemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_experiment_template(
        self,
        *,
        body: ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateExperimentTemplateResponse, CreateExperimentTemplateErrorBody]:
        """Creates an experiment template. An experiment template includes the following components: Targets: A target
        can be a specific resource in your Amazon Web Services environment, or one or more resources that match criteria
        that you specify, for example, resources that have specific tags. Actions: The actions to carry out on the
        target. You can specify multiple actions, the duration of each action, and when to start each action during an
        experiment. Stop conditions: If a stop condition is triggered while an experiment is running, the experiment is
        automatically stopped. You can define a stop condition as a CloudWatch alarm. For more information, see
        experiment templates in the Fault Injection Service User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/experimentTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateExperimentTemplateResponse],
            error_mapper=create_experiment_template_error_mapper,
            request_options=request_options,
        )

    def delete_experiment_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteExperimentTemplateResponse, DeleteExperimentTemplateErrorBody]:
        """Deletes the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/experimentTemplates/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteExperimentTemplateResponse],
            error_mapper=delete_experiment_template_error_mapper,
            request_options=request_options,
        )

    def get_experiment_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetExperimentTemplateResponse, GetExperimentTemplateErrorBody]:
        """Gets information about the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experimentTemplates/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetExperimentTemplateResponse],
            error_mapper=get_experiment_template_error_mapper,
            request_options=request_options,
        )

    def list_experiment_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExperimentTemplatesResponse, ListExperimentTemplatesErrorBody]:
        """Lists your experiment templates.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experimentTemplates"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExperimentTemplatesResponse],
            error_mapper=list_experiment_templates_error_mapper,
            request_options=request_options,
        )

    def update_experiment_template(
        self,
        id_: str,
        *,
        body: (
            ExperimentTemplatesRequestUpdateExperimentTemplate
            | ExperimentTemplatesRequestUpdateExperimentTemplateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateExperimentTemplateResponse, UpdateExperimentTemplateErrorBody]:
        """Updates the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/experimentTemplates/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExperimentTemplatesRequestUpdateExperimentTemplate
                    | ExperimentTemplatesRequestUpdateExperimentTemplateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateExperimentTemplateResponse],
            error_mapper=update_experiment_template_error_mapper,
            request_options=request_options,
        )


class AsyncExperimentTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_experiment_template(
        self,
        *,
        body: ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateExperimentTemplateResponse, CreateExperimentTemplateErrorBody]:
        """Creates an experiment template. An experiment template includes the following components: Targets: A target
        can be a specific resource in your Amazon Web Services environment, or one or more resources that match criteria
        that you specify, for example, resources that have specific tags. Actions: The actions to carry out on the
        target. You can specify multiple actions, the duration of each action, and when to start each action during an
        experiment. Stop conditions: If a stop condition is triggered while an experiment is running, the experiment is
        automatically stopped. You can define a stop condition as a CloudWatch alarm. For more information, see
        experiment templates in the Fault Injection Service User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/experimentTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExperimentTemplatesRequest | ExperimentTemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateExperimentTemplateResponse],
            error_mapper=create_experiment_template_error_mapper,
            request_options=request_options,
        )

    async def delete_experiment_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteExperimentTemplateResponse, DeleteExperimentTemplateErrorBody]:
        """Deletes the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/experimentTemplates/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteExperimentTemplateResponse],
            error_mapper=delete_experiment_template_error_mapper,
            request_options=request_options,
        )

    async def get_experiment_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetExperimentTemplateResponse, GetExperimentTemplateErrorBody]:
        """Gets information about the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experimentTemplates/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetExperimentTemplateResponse],
            error_mapper=get_experiment_template_error_mapper,
            request_options=request_options,
        )

    async def list_experiment_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExperimentTemplatesResponse, ListExperimentTemplatesErrorBody]:
        """Lists your experiment templates.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experimentTemplates"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExperimentTemplatesResponse],
            error_mapper=list_experiment_templates_error_mapper,
            request_options=request_options,
        )

    async def update_experiment_template(
        self,
        id_: str,
        *,
        body: (
            ExperimentTemplatesRequestUpdateExperimentTemplate
            | ExperimentTemplatesRequestUpdateExperimentTemplateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateExperimentTemplateResponse, UpdateExperimentTemplateErrorBody]:
        """Updates the specified experiment template.

        Args:
            id_: The ID of the experiment template.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/experimentTemplates/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExperimentTemplatesRequestUpdateExperimentTemplate
                    | ExperimentTemplatesRequestUpdateExperimentTemplateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateExperimentTemplateResponse],
            error_mapper=update_experiment_template_error_mapper,
            request_options=request_options,
        )
