"""MonitoringService의 단위 테스트."""

from os_lab_studio.application.monitoring_service import MonitoringService
from tests.fakes import FakeSystemProbe


def test_get_cpu_info() -> None:
    # Arrange: 테스트에 필요한 객체 준비
    probe = FakeSystemProbe()
    service = MonitoringService(probe)

    # Act: 테스트할 기능 실행
    cpu = service.get_cpu_info()

    # Assert: 실행 결과 검증
    assert cpu.percent == 25.0
    assert cpu.physical_cores == 4
    assert cpu.logical_cores == 8


def test_get_memory_info() -> None:
    # Arrange
    probe = FakeSystemProbe()
    service = MonitoringService(probe)

    # Act
    memory = service.get_memory_info()

    # Assert
    assert memory.total == 16 * 1024**3
    assert memory.available == 8 * 1024**3
    assert memory.used == 8 * 1024**3
    assert memory.percent == 50.0
