from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.actions import Actions
from .apis.experiment_templates import ExperimentTemplates
from .apis.experiments import Experiments
from .apis.operations import Operations
from .apis.safety_levers import SafetyLevers
from .apis.tagging import Tagging
from .apis.target_resource_types import TargetResourceTypes
from .apis.targetaccountconfigurations import Targetaccountconfigurations
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonFaultInjectionSimulatorClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonFaultInjectionSimulatorClient(BaseAmazonFaultInjectionSimulatorClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonFaultInjectionSimulatorClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_FAULT_INJECTION_SIMULATOR_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def actions(self) -> Actions:
        return Actions(self._raw_client, self._server, self._auth)

    @cached_property
    def experiment_templates(self) -> ExperimentTemplates:
        return ExperimentTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def experiments(self) -> Experiments:
        return Experiments(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def safety_levers(self) -> SafetyLevers:
        return SafetyLevers(self._raw_client, self._server, self._auth)

    @cached_property
    def tagging(self) -> Tagging:
        return Tagging(self._raw_client, self._server, self._auth)

    @cached_property
    def target_resource_types(self) -> TargetResourceTypes:
        return TargetResourceTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def targetaccountconfigurations(self) -> Targetaccountconfigurations:
        return Targetaccountconfigurations(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonFaultInjectionSimulatorClient
