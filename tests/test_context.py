"""AppContext 클래스 테스트."""

from dataclasses import FrozenInstanceError

import pytest

from os_lab_studio.context import AppContext


def test_app_name() -> None:
    """프로그램 이름이 정상적으로 저장되는지 검사한다."""
    context = AppContext(app_name="OS Lab Studio")

    assert context.app_name == "OS Lab Studio"


def test_context_is_frozen() -> None:
    """객체 생성 후 필드 변경이 불가능한지 검사한다."""
    context = AppContext(app_name="OS Lab Studio")

    with pytest.raises(FrozenInstanceError):
        context.app_name = "New Studio"
