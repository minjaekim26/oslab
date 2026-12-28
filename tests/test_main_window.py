"""메인 창 테스트.

offscreen 플랫폼에서 창 제목과 중앙 위젯이 생기는지만 확인한다.
"""

from __future__ import annotations

from os_lab_studio.app import build_context, create_application, create_main_window


def test_main_window_uses_name_from_context() -> None:
    create_application([])
    window = create_main_window(build_context())

    assert window.windowTitle() == "OS Lab Studio"
    assert window.centralWidget() is not None
