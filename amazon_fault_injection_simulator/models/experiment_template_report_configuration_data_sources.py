from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiment_template_report_configuration_cloud_watch_dashboard import (
    ExperimentTemplateReportConfigurationCloudWatchDashboard,
    ExperimentTemplateReportConfigurationCloudWatchDashboardDict,
)


class ExperimentTemplateReportConfigurationDataSources(SdkBaseModel):
    cloud_watch_dashboards: Optional[list[ExperimentTemplateReportConfigurationCloudWatchDashboard]] = Field(
        default=UNSET, alias="cloudWatchDashboards"
    )
    """The CloudWatch dashboards to include as data sources in the experiment report."""


class ExperimentTemplateReportConfigurationDataSourcesDict(TypedDict):
    cloud_watch_dashboards: NotRequired[list[ExperimentTemplateReportConfigurationCloudWatchDashboardDict]]
