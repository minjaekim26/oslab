"""조립 결과.

화면과 서비스가 주고받는 객체는 이 모듈의 자료형으로 둔다.
Qt, psutil, SQLite는 여기서 다루지 않는다.
"""

from __future__ import annotations

from dataclasses import dataclass

from os_lab_studio.application.monitoring_service import MonitoringService


@dataclass(frozen=True)
class AppContext:
    """프로그램이 실행되는 동안 유지되는 조립 결과.

    0단계에는 창 제목으로 쓸 이름만 있다.
    이후 단계에서 시스템 프로브, 기록 저장소, 실습 서비스를 필드에 추가한다.
    """

    app_name: str
    monitoring_service: MonitoringService