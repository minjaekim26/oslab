import sys

from PySide6.QtWidgets import QApplication

from .presentation.main_window import MainWindow


def run() -> int:
    """애플리케이션 초기화 및 실행"""

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    return app.exec()
