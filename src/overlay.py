from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QLabel, QHBoxLayout, QWidget


class ActionOverlay(QWidget):
    def __init__(self):
        flags = (
            Qt.WindowType.Tool
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.WindowTransparentForInput
            | Qt.WindowType.WindowDoesNotAcceptFocus
        )

        super().__init__(None, flags)

        self.label = QLabel("●  SlidePilot  ·  Ready")
        self.label.setStyleSheet("""
            QLabel {
                background-color: rgba(25, 32, 45, 235);
                color: white;
                border: 1px solid rgba(255, 255, 255, 35);
                border-radius: 12px;
                padding: 14px 20px;
                font-size: 14px;
            }
        """)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.label)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.show_ready)

        self.show_ready()

    def position_overlay(self):
        self.adjustSize()

        screen = QApplication.primaryScreen().availableGeometry()

        self.move(
            screen.right() - self.width() - 25,
            screen.top() + 25
        )

    def show_action(self, action):
        text = action.replace("_", " ").title()

        self.label.setText(f"✓  SlidePilot  ·  {text}")

        self.position_overlay()
        self.show()
        self.raise_()

        self.timer.start(2000)

    def show_ready(self):
        self.label.setText("●  SlidePilot  ·  Ready")

        self.position_overlay()
        self.show()
