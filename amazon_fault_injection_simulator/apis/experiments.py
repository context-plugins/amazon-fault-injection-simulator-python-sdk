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
from ..errors.get_experiment_error import GetExperimentErrorBody, get_experiment_error_mapper
from ..errors.list_experiments_error import ListExperimentsErrorBody, list_experiments_error_mapper
from ..errors.start_experiment_error import StartExperimentErrorBody, start_experiment_error_mapper
from ..errors.stop_experiment_error import StopExperimentErrorBody, stop_experiment_error_mapper
from ..models.experiments_request import ExperimentsRequest, ExperimentsRequestDict
from ..models.get_experiment_response import GetExperimentResponse
from ..models.list_experiments_response import ListExperimentsResponse
from ..models.start_experiment_response import StartExperimentResponse
from ..models.stop_experiment_response import StopExperimentResponse
from ..server.server import Server


class Experiments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExperimentsWithRawResponse(client, server, auth)

    def get_experiment(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetExperimentResponse:
        """Gets information about the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_experiment(id_, request_options=request_options))

    def list_experiments(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        experiment_template_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExperimentsResponse:
        """Lists your experiments.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            experiment_template_id: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_experiments(
                max_results=max_results,
                next_token=next_token,
                experiment_template_id=experiment_template_id,
                request_options=request_options,
            ),
        )

    def start_experiment(
        self,
        *,
        body: ExperimentsRequest | ExperimentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartExperimentResponse:
        """Starts running an experiment from the specified experiment template.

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
        return unwrap(self._with_raw_response.start_experiment(body=body, request_options=request_options))

    def stop_experiment(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopExperimentResponse:
        """Stops the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.stop_experiment(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> ExperimentsWithRawResponse:
        return self._with_raw_response


class AsyncExperiments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExperimentsWithRawResponse(client, server, auth)

    async def get_experiment(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetExperimentResponse:
        """Gets information about the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_experiment(id_, request_options=request_options))

    async def list_experiments(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        experiment_template_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExperimentsResponse:
        """Lists your experiments.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            experiment_template_id: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_experiments(
                max_results=max_results,
                next_token=next_token,
                experiment_template_id=experiment_template_id,
                request_options=request_options,
            ),
        )

    async def start_experiment(
        self,
        *,
        body: ExperimentsRequest | ExperimentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartExperimentResponse:
        """Starts running an experiment from the specified experiment template.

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
        return unwrap(await self._with_raw_response.start_experiment(body=body, request_options=request_options))

    async def stop_experiment(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopExperimentResponse:
        """Stops the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.stop_experiment(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncExperimentsWithRawResponse:
        return self._with_raw_response


class ExperimentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_experiment(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetExperimentResponse, GetExperimentErrorBody]:
        """Gets information about the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetExperimentResponse],
            error_mapper=get_experiment_error_mapper,
            request_options=request_options,
        )

    def list_experiments(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        experiment_template_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExperimentsResponse, ListExperimentsErrorBody]:
        """Lists your experiments.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            experiment_template_id: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("experimentTemplateId", experiment_template_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExperimentsResponse],
            error_mapper=list_experiments_error_mapper,
            request_options=request_options,
        )

    def start_experiment(
        self,
        *,
        body: ExperimentsRequest | ExperimentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartExperimentResponse, StartExperimentErrorBody]:
        """Starts running an experiment from the specified experiment template.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/experiments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExperimentsRequest | ExperimentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartExperimentResponse],
            error_mapper=start_experiment_error_mapper,
            request_options=request_options,
        )

    def stop_experiment(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopExperimentResponse, StopExperimentErrorBody]:
        """Stops the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/experiments/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopExperimentResponse],
            error_mapper=stop_experiment_error_mapper,
            request_options=request_options,
        )


class AsyncExperimentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_experiment(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetExperimentResponse, GetExperimentErrorBody]:
        """Gets information about the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetExperimentResponse],
            error_mapper=get_experiment_error_mapper,
            request_options=request_options,
        )

    async def list_experiments(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        experiment_template_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExperimentsResponse, ListExperimentsErrorBody]:
        """Lists your experiments.

        Args:
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            experiment_template_id: The ID of the experiment template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("experimentTemplateId", experiment_template_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExperimentsResponse],
            error_mapper=list_experiments_error_mapper,
            request_options=request_options,
        )

    async def start_experiment(
        self,
        *,
        body: ExperimentsRequest | ExperimentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartExperimentResponse, StartExperimentErrorBody]:
        """Starts running an experiment from the specified experiment template.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/experiments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExperimentsRequest | ExperimentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartExperimentResponse],
            error_mapper=start_experiment_error_mapper,
            request_options=request_options,
        )

    async def stop_experiment(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopExperimentResponse, StopExperimentErrorBody]:
        """Stops the specified experiment.

        Args:
            id_: The ID of the experiment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/experiments/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopExperimentResponse],
            error_mapper=stop_experiment_error_mapper,
            request_options=request_options,
        )
