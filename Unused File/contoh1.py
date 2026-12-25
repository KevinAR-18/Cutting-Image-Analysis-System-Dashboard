import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QCheckBox
)
from PySide6.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # ================= WINDOW =================
        self.setWindowTitle("Control Panel")
        self.setFixedSize(1024, 600)

        # ================= MAIN LAYOUT =================
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(5, 5, 5, 5)

        # ================= LEFT PANEL =================
        left_panel = QFrame()
        left_panel.setFixedWidth(380)
        left_panel.setFrameShape(QFrame.StyledPanel)
        left_layout = QVBoxLayout(left_panel)

        # ---------- STATUS ----------
        status = QLabel("UV Lens : OFF   |   Pump : OFF")
        status.setAlignment(Qt.AlignCenter)
        status.setStyleSheet("font-weight:bold; background:#ddd; padding:6px;")
        left_layout.addWidget(status)

        # ---------- AXIS CONTROL ----------
        axis_layout = QGridLayout()

        btn_up = QPushButton("↑")
        btn_down = QPushButton("↓")
        btn_left = QPushButton("←")
        btn_right = QPushButton("→")

        for b in [btn_up, btn_down, btn_left, btn_right]:
            b.setFixedSize(60, 60)

        axis_layout.addWidget(btn_up, 0, 1)
        axis_layout.addWidget(btn_left, 1, 0)
        axis_layout.addWidget(btn_right, 1, 2)
        axis_layout.addWidget(btn_down, 2, 1)

        left_layout.addLayout(axis_layout)

        # ---------- Z AXIS ----------
        z_layout = QVBoxLayout()
        z_up = QPushButton("Z ↑")
        z_down = QPushButton("Z ↓")

        z_up.setFixedSize(80, 50)
        z_down.setFixedSize(80, 50)

        z_layout.addWidget(z_up)
        z_layout.addWidget(z_down)
        left_layout.addLayout(z_layout)

        # ---------- ZEROING ----------
        zero_layout = QHBoxLayout()
        btn_zeroing = QPushButton("Zeroing")
        btn_gozero = QPushButton("Go Zero")
        zero_layout.addWidget(btn_zeroing)
        zero_layout.addWidget(btn_gozero)
        left_layout.addLayout(zero_layout)

        # ---------- UV & PUMP ----------
        control_layout = QHBoxLayout()
        uv_toggle = QCheckBox("UV Lens")
        pump_btn = QPushButton("Pump")
        control_layout.addWidget(uv_toggle)
        control_layout.addWidget(pump_btn)
        left_layout.addLayout(control_layout)

        left_layout.addStretch()

        # ================= RIGHT PANEL (CAMERA) =================
        camera_panel = QFrame()
        camera_panel.setFrameShape(QFrame.StyledPanel)
        cam_layout = QVBoxLayout(camera_panel)

        camera_label = QLabel("CAMERA")
        camera_label.setAlignment(Qt.AlignCenter)
        camera_label.setStyleSheet(
            "background:black; color:white; font-size:32px;"
        )
        cam_layout.addWidget(camera_label)

        # ================= ADD TO MAIN =================
        main_layout.addWidget(left_panel)
        main_layout.addWidget(camera_panel)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
