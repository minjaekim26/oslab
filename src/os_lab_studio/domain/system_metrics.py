"""시스템 모니터링에 사용되는 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CpuInfo:
    """CPU의 사용률과 코어 정보를 저장한다."""

    percent: float
    physical_cores: int | None
    logical_cores: int | None


@dataclass(frozen=True)
class MemoryInfo:
    """물리 메모리의 사용 정보를 저장한다."""

    total: int
    available: int
    used: int
    percent: float
