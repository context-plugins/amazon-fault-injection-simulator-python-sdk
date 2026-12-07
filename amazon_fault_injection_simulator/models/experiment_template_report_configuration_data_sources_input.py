from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_configuration_cloud_watch_dashboard_input import (
    ReportConfigurationCloudWatchDashboardInput,
    ReportConfigurationCloudWatchDashboardInputDict,
)


class ExperimentTemplateReportConfigurationDataSourcesInput(SdkBaseModel):
    cloud_watch_dashboards: Optional[list[ReportConfigurationCloudWatchDashboardInput]] = Field(
        default=UNSET, alias="cloudWatchDashboards"
    )
    """The CloudWatch dashboards to include as data sources in the experiment report."""


class ExperimentTemplateReportConfigurationDataSourcesInputDict(TypedDict):
    cloud_watch_dashboards: NotRequired[list[ReportConfigurationCloudWatchDashboardInputDict]]
