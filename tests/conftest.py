"""테스트 공통 설정.

Qt 위젯 테스트는 모니터 없이 offscreen 플랫폼에서 돌린다.
플랫폼 값은 PySide6를 불러오기 전에 정해져 있어야 한다.
"""

from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
