"""프로그램 시작점.

조립과 화면 생성은 app.py에 맡기고, 이 모듈은 실행만 요청한다.
"""

from __future__ import annotations

from os_lab_studio.app import run


def main() -> None:
    """이벤트 루프가 끝나면 그 종료 코드로 프로세스를 끝낸다."""
    raise SystemExit(run())


if __name__ == "__main__":
    main()
