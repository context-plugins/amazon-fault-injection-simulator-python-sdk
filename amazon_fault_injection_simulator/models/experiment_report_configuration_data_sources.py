from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_report_configuration_cloud_watch_dashboard import (
    ExperimentReportConfigurationCloudWatchDashboard,
    ExperimentReportConfigurationCloudWatchDashboardDict,
)


class ExperimentReportConfigurationDataSources(SdkBaseModel):
    cloud_watch_dashboards: Optional[list[ExperimentReportConfigurationCloudWatchDashboard]] = Field(
        default=UNSET, alias="cloudWatchDashboards"
    )
    """The CloudWatch dashboards to include as data sources in the experiment report."""


class ExperimentReportConfigurationDataSourcesDict(TypedDict):
    cloud_watch_dashboards: NotRequired[list[ExperimentReportConfigurationCloudWatchDashboardDict]]
