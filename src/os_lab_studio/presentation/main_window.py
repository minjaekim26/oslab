"""메인 창.

보여주는 일만 담당한다. 측정, 저장, 알고리즘은 알지 못한다.
"""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QMainWindow, QVBoxLayout, QWidget


class MainWindow(QMainWindow):
    """0단계의 빈 작업 창.

    제목은 조립 계층이 넘긴 프로그램 이름을 그대로 쓴다.
    """

    def __init__(self, app_name: str) -> None:
        super().__init__()
        self.setWindowTitle(app_name)
        self.setMinimumSize(800, 520)

        root = QWidget()
        layout = QVBoxLayout(root)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(12)

        title = QLabel(app_name)
        title.setObjectName("titleLabel")
        description = QLabel(
            "0단계 골격입니다.\n"
            "프로그램 시작은 main.py, 화면과 서비스의 조립은 app.py 입니다."
        )
        description.setObjectName("descriptionLabel")
        description.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addStretch(1)
        self.setCentralWidget(root)
        self.setStyleSheet(
            """
            QMainWindow { background: #f4f5f7; }
            QLabel#titleLabel { font-size: 28px; font-weight: 600; color: #1c2430; }
            QLabel#descriptionLabel { font-size: 15px; color: #3d4654; }
            """
        )
