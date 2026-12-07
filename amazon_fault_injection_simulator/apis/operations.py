from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_experiment_resolved_targets_error import (
    ListExperimentResolvedTargetsErrorBody,
    list_experiment_resolved_targets_error_mapper,
)
from ..models.list_experiment_resolved_targets_response import ListExperimentResolvedTargetsResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def list_experiment_resolved_targets(
        self,
        experiment_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        target_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExperimentResolvedTargetsResponse:
        """Lists the resolved targets information of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            target_name: The name of the target.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.list_experiment_resolved_targets(
                experiment_id,
                max_results=max_results,
                next_token=next_token,
                target_name=target_name,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def list_experiment_resolved_targets(
        self,
        experiment_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        target_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExperimentResolvedTargetsResponse:
        """Lists the resolved targets information of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            target_name: The name of the target.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_experiment_resolved_targets(
                experiment_id,
                max_results=max_results,
                next_token=next_token,
                target_name=target_name,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_experiment_resolved_targets(
        self,
        experiment_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        target_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExperimentResolvedTargetsResponse, ListExperimentResolvedTargetsErrorBody]:
        """Lists the resolved targets information of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            target_name: The name of the target.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{experimentId}/resolvedTargets"),
            path_params=[param[str]("experimentId", experiment_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("targetName", target_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExperimentResolvedTargetsResponse],
            error_mapper=list_experiment_resolved_targets_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_experiment_resolved_targets(
        self,
        experiment_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        target_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExperimentResolvedTargetsResponse, ListExperimentResolvedTargetsErrorBody]:
        """Lists the resolved targets information of the specified experiment.

        Args:
            experiment_id: The ID of the experiment.
            max_results: The maximum number of results to return with a single call. To retrieve the remaining results,
                make another call with the returned nextToken value.
            next_token: The token for the next page of results.
            target_name: The name of the target.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/experiments/{experimentId}/resolvedTargets"),
            path_params=[param[str]("experimentId", experiment_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("targetName", target_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExperimentResolvedTargetsResponse],
            error_mapper=list_experiment_resolved_targets_error_mapper,
            request_options=request_options,
        )
