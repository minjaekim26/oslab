"""프로그램 조립과 실행.

이 모듈만 구체적인 화면과 이후의 서비스 구현을 만든다.
화면 코드는 여기서 만든 문맥을 전달받아 사용한다.
"""

from __future__ import annotations

import sys

from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication

from os_lab_studio.context import AppContext
from os_lab_studio.presentation.main_window import MainWindow

from os_lab_studio.application.monitoring_service import MonitoringService
from os_lab_studio.infrastructure.psutil_system_probe import PsutilSystemProbe

# 한국어 화면의 기본 글꼴. 없으면 Qt가 다음 후보를 고른다.
_UI_FONT_FAMILIES = ("Malgun Gothic", "Segoe UI")

def build_context() -> AppContext:
    """프로그램 실행에 필요한 객체를 생성하고 연결한다."""

    probe = PsutilSystemProbe()
    service = MonitoringService(probe)

    return AppContext(
        app_name="OS Lab Studio",
        monitoring_service=service,
    )



def create_application(argv: list[str] | None = None) -> QApplication:
    """Qt 애플리케이션을 반환한다.

    Qt는 프로세스 안에서 QApplication을 한 번만 허용한다.
    테스트처럼 이미 만들어진 경우에는 그 객체를 다시 쓴다.
    """
    existing = QApplication.instance()
    if isinstance(existing, QApplication):
        application = existing
    else:
        application = QApplication(list(sys.argv if argv is None else argv))
    font = QFont()
    font.setFamilies(list(_UI_FONT_FAMILIES))
    font.setPointSize(10)
    application.setFont(font)
    return application


def create_main_window(context: AppContext) -> MainWindow:
    """조립된 문맥으로 메인 창을 만든다."""
    return MainWindow(context.app_name)


def run(argv: list[str] | None = None) -> int:
    """창을 표시하고 Qt 이벤트 루프를 실행한다."""
    application = create_application(argv)
    window = create_main_window(build_context())
    window.show()
    return application.exec()
