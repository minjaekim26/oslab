"""psutil을 이용한 실제 시스템 정보 수집."""

from __future__ import annotations

import psutil

from os_lab_studio.domain.system_metrics import CpuInfo, MemoryInfo


class PsutilSystemProbe:
    """운영체제의 CPU 및 물리 메모리 정보를 수집한다."""

    def get_cpu_info(self) -> CpuInfo:
        """CPU 사용률과 코어 정보를 반환한다."""

        return CpuInfo(
            percent=psutil.cpu_percent(interval=1.0),
            physical_cores=psutil.cpu_count(logical=False),
            logical_cores=psutil.cpu_count(logical=True),
        )

    def get_memory_info(self) -> MemoryInfo:
        """물리 메모리 정보를 반환한다."""

        memory = psutil.virtual_memory()

        return MemoryInfo(
            total=memory.total,
            available=memory.available,
            used=memory.used,
            percent=memory.percent,
        )
