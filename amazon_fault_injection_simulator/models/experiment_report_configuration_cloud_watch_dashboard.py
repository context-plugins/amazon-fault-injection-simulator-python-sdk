from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExperimentReportConfigurationCloudWatchDashboard(SdkBaseModel):
    dashboard_identifier: Optional[str] = Field(default=UNSET, alias="dashboardIdentifier")
    """The Amazon Resource Name (ARN) of the CloudWatch dashboard to include in the experiment report."""


class ExperimentReportConfigurationCloudWatchDashboardDict(TypedDict):
    dashboard_identifier: NotRequired[str]
