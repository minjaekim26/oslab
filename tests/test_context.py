"""AppContext 클래스 테스트."""

from dataclasses import FrozenInstanceError

import pytest

from os_lab_studio.context import AppContext
from os_lab_studio.application.monitoring_service import MonitoringService
from tests.fakes import FakeSystemProbe


def test_app_name() -> None:
    service = MonitoringService(FakeSystemProbe())

    context = AppContext(
        app_name="OS Lab Studio",
        monitoring_service=service,
    )

    assert context.app_name == "OS Lab Studio"


def test_context_is_frozen() -> None:
    service = MonitoringService(FakeSystemProbe())

    context = AppContext(
        app_name="OS Lab Studio",
        monitoring_service=service,
    )

    with pytest.raises(FrozenInstanceError):
        context.app_name = "New Studio"


def test_monitoring_service_injection() -> None:
    service = MonitoringService(FakeSystemProbe())

    context = AppContext(
        app_name="OS Lab Studio",
        monitoring_service=service,
    )

    assert context.monitoring_service is service
