"""조립 계층 테스트.

화면 도구 없이 확인할 수 있는 동작만 검사한다.
"""

from __future__ import annotations

from os_lab_studio.app import build_context


def test_build_context_provides_program_name() -> None:
    context = build_context()

    assert context.app_name == "OS Lab Studio"
