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
from ..errors.get_action_error import GetActionErrorBody, get_action_error_mapper
from ..errors.list_actions_error import ListActionsErrorBody, list_actions_error_mapper
from ..models.get_action_response import GetActionResponse
from ..models.list_actions_response import ListActionsResponse
from ..server.server import Server


class Actions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ActionsWithRawResponse(client, server, auth)

    def get_action(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetActionResponse:
        """Gets information about the specified FIS action.

        Args:
            id_: The ID of the action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_action(id_, request_options=request_options))

    def list_actions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListActionsResponse:
        """Lists the available FIS actions.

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
            self._with_raw_response.list_actions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ActionsWithRawResponse:
        return self._with_raw_response


class AsyncActions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncActionsWithRawResponse(client, server, auth)

    async def get_action(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetActionResponse:
        """Gets information about the specified FIS action.

        Args:
            id_: The ID of the action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_action(id_, request_options=request_options))

    async def list_actions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListActionsResponse:
        """Lists the available FIS actions.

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
            await self._with_raw_response.list_actions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncActionsWithRawResponse:
        return self._with_raw_response


class ActionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_action(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetActionResponse, GetActionErrorBody]:
        """Gets information about the specified FIS action.

        Args:
            id_: The ID of the action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/actions/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetActionResponse],
            error_mapper=get_action_error_mapper,
            request_options=request_options,
        )

    def list_actions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListActionsResponse, ListActionsErrorBody]:
        """Lists the available FIS actions.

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
            url_template=self._server.default("/actions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListActionsResponse],
            error_mapper=list_actions_error_mapper,
            request_options=request_options,
        )


class AsyncActionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_action(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetActionResponse, GetActionErrorBody]:
        """Gets information about the specified FIS action.

        Args:
            id_: The ID of the action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/actions/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetActionResponse],
            error_mapper=get_action_error_mapper,
            request_options=request_options,
        )

    async def list_actions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListActionsResponse, ListActionsErrorBody]:
        """Lists the available FIS actions.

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
            url_template=self._server.default("/actions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListActionsResponse],
            error_mapper=list_actions_error_mapper,
            request_options=request_options,
        )
