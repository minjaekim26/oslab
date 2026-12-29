"""시스템 정보 수집 인터페이스."""

from __future__ import annotations

from typing import Protocol

from os_lab_studio.domain.system_metrics import CpuInfo, MemoryInfo


class SystemProbe(Protocol):
    """시스템 정보를 제공하는 객체가 지켜야 할 인터페이스."""

    def get_cpu_info(self) -> CpuInfo:
        """CPU 정보를 반환한다."""
        ...

    def get_memory_info(self) -> MemoryInfo:
        """물리 메모리 정보를 반환한다."""
        ...
