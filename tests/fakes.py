"""테스트에 사용하는 가상 시스템 측정 객체."""

from __future__ import annotations

from os_lab_studio.domain.system_metrics import CpuInfo, MemoryInfo


class FakeSystemProbe:
    """실제 운영체제에 접근하지 않고 고정된 정보를 반환한다."""

    def get_cpu_info(self) -> CpuInfo:
        return CpuInfo(
            percent=25.0,
            physical_cores=4,
            logical_cores=8,
        )

    def get_memory_info(self) -> MemoryInfo:
        return MemoryInfo(
            total=16 * 1024**3,
            available=8 * 1024**3,
            used=8 * 1024**3,
            percent=50.0,
        )
