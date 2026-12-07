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
from ..errors.get_safety_lever_error import GetSafetyLeverErrorBody, get_safety_lever_error_mapper
from ..errors.update_safety_lever_state_error import (
    UpdateSafetyLeverStateErrorBody,
    update_safety_lever_state_error_mapper,
)
from ..models.get_safety_lever_response import GetSafetyLeverResponse
from ..models.safety_levers_state_request import SafetyLeversStateRequest, SafetyLeversStateRequestDict
from ..models.update_safety_lever_state_response import UpdateSafetyLeverStateResponse
from ..server.server import Server


class SafetyLevers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SafetyLeversWithRawResponse(client, server, auth)

    def get_safety_lever(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSafetyLeverResponse:
        """Gets information about the specified safety lever.

        Args:
            id_: The ID of the safety lever.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_safety_lever(id_, request_options=request_options))

    def update_safety_lever_state(
        self,
        id_: str,
        *,
        body: SafetyLeversStateRequest | SafetyLeversStateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSafetyLeverStateResponse:
        """Updates the specified safety lever state.

        Args:
            id_: The ID of the safety lever.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.update_safety_lever_state(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SafetyLeversWithRawResponse:
        return self._with_raw_response


class AsyncSafetyLevers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSafetyLeversWithRawResponse(client, server, auth)

    async def get_safety_lever(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSafetyLeverResponse:
        """Gets information about the specified safety lever.

        Args:
            id_: The ID of the safety lever.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_safety_lever(id_, request_options=request_options))

    async def update_safety_lever_state(
        self,
        id_: str,
        *,
        body: SafetyLeversStateRequest | SafetyLeversStateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSafetyLeverStateResponse:
        """Updates the specified safety lever state.

        Args:
            id_: The ID of the safety lever.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException ``error`` is ``ValidationException
                | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_safety_lever_state(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSafetyLeversWithRawResponse:
        return self._with_raw_response


class SafetyLeversWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_safety_lever(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSafetyLeverResponse, GetSafetyLeverErrorBody]:
        """Gets information about the specified safety lever.

        Args:
            id_: The ID of the safety lever.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/safetyLevers/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSafetyLeverResponse],
            error_mapper=get_safety_lever_error_mapper,
            request_options=request_options,
        )

    def update_safety_lever_state(
        self,
        id_: str,
        *,
        body: SafetyLeversStateRequest | SafetyLeversStateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSafetyLeverStateResponse, UpdateSafetyLeverStateErrorBody]:
        """Updates the specified safety lever state.

        Args:
            id_: The ID of the safety lever.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/safetyLevers/{id}/state"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SafetyLeversStateRequest | SafetyLeversStateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSafetyLeverStateResponse],
            error_mapper=update_safety_lever_state_error_mapper,
            request_options=request_options,
        )


class AsyncSafetyLeversWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_safety_lever(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSafetyLeverResponse, GetSafetyLeverErrorBody]:
        """Gets information about the specified safety lever.

        Args:
            id_: The ID of the safety lever.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/safetyLevers/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSafetyLeverResponse],
            error_mapper=get_safety_lever_error_mapper,
            request_options=request_options,
        )

    async def update_safety_lever_state(
        self,
        id_: str,
        *,
        body: SafetyLeversStateRequest | SafetyLeversStateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSafetyLeverStateResponse, UpdateSafetyLeverStateErrorBody]:
        """Updates the specified safety lever state.

        Args:
            id_: The ID of the safety lever.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/safetyLevers/{id}/state"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SafetyLeversStateRequest | SafetyLeversStateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSafetyLeverStateResponse],
            error_mapper=update_safety_lever_state_error_mapper,
            request_options=request_options,
        )
