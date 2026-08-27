from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class SplashScreen(QWidget):
    def __init__(self, on_finished):
        super().__init__()

        self.on_finished = on_finished

        self.setFixedSize(600, 400)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)

        self._build_ui()

        QTimer.singleShot(1800, self._finish)

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("GeoClock")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 36, QFont.Bold))

        subtitle = QLabel("World clocks & time zones")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setFont(QFont("Arial", 14))

        layout.addWidget(title)
        layout.addWidget(subtitle)

    def _finish(self):
        self.close()
        self.on_finished()