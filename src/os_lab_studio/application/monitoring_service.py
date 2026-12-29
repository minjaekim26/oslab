"""시스템 모니터링 기능을 제공하는 서비스."""

from __future__ import annotations

from os_lab_studio.domain.system_metrics import CpuInfo, MemoryInfo
from os_lab_studio.ports.system_probe import SystemProbe


class MonitoringService:
    """시스템 측정 기능을 관리한다."""

    def __init__(self, probe: SystemProbe) -> None:
        self._probe = probe

    def get_cpu_info(self) -> CpuInfo:
        """CPU 정보를 조회한다."""
        return self._probe.get_cpu_info()

    def get_memory_info(self) -> MemoryInfo:
        """물리 메모리 정보를 조회한다."""
        return self._probe.get_memory_info()
