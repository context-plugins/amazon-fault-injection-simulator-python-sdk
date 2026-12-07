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
from ..errors.get_target_resource_type_error import (
    GetTargetResourceTypeErrorBody,
    get_target_resource_type_error_mapper,
)
from ..errors.list_target_resource_types_error import (
    ListTargetResourceTypesErrorBody,
    list_target_resource_types_error_mapper,
)
from ..models.get_target_resource_type_response import GetTargetResourceTypeResponse
from ..models.list_target_resource_types_response import ListTargetResourceTypesResponse
from ..server.server import Server


class TargetResourceTypes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TargetResourceTypesWithRawResponse(client, server, auth)

    def get_target_resource_type(
        self, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTargetResourceTypeResponse:
        """Gets information about the specified resource type.

        Args:
            resource_type: The resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_target_resource_type(resource_type, request_options=request_options))

    def list_target_resource_types(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTargetResourceTypesResponse:
        """Lists the target resource types.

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
            self._with_raw_response.list_target_resource_types(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TargetResourceTypesWithRawResponse:
        return self._with_raw_response


class AsyncTargetResourceTypes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTargetResourceTypesWithRawResponse(client, server, auth)

    async def get_target_resource_type(
        self, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTargetResourceTypeResponse:
        """Gets information about the specified resource type.

        Args:
            resource_type: The resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_target_resource_type(resource_type, request_options=request_options)
        )

    async def list_target_resource_types(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTargetResourceTypesResponse:
        """Lists the target resource types.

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
            await self._with_raw_response.list_target_resource_types(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTargetResourceTypesWithRawResponse:
        return self._with_raw_response


class TargetResourceTypesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_target_resource_type(
        self, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTargetResourceTypeResponse, GetTargetResourceTypeErrorBody]:
        """Gets information about the specified resource type.

        Args:
            resource_type: The resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/targetResourceTypes/{resourceType}"),
            path_params=[param[str]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTargetResourceTypeResponse],
            error_mapper=get_target_resource_type_error_mapper,
            request_options=request_options,
        )

    def list_target_resource_types(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTargetResourceTypesResponse, ListTargetResourceTypesErrorBody]:
        """Lists the target resource types.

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
            url_template=self._server.default("/targetResourceTypes"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTargetResourceTypesResponse],
            error_mapper=list_target_resource_types_error_mapper,
            request_options=request_options,
        )


class AsyncTargetResourceTypesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_target_resource_type(
        self, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTargetResourceTypeResponse, GetTargetResourceTypeErrorBody]:
        """Gets information about the specified resource type.

        Args:
            resource_type: The resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/targetResourceTypes/{resourceType}"),
            path_params=[param[str]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTargetResourceTypeResponse],
            error_mapper=get_target_resource_type_error_mapper,
            request_options=request_options,
        )

    async def list_target_resource_types(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTargetResourceTypesResponse, ListTargetResourceTypesErrorBody]:
        """Lists the target resource types.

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
            url_template=self._server.default("/targetResourceTypes"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTargetResourceTypesResponse],
            error_mapper=list_target_resource_types_error_mapper,
            request_options=request_options,
        )
