from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtCore import Qt
from widgets.servo_button import ServoButton  # atau toggle_button

class UVSetup:
    @staticmethod
    def setup(ui, main_window):
        layout = QVBoxLayout(ui.framebtnUVLens)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # bikin toggle
        main_window.uv_button = ServoButton()
        layout.addWidget(main_window.uv_button)

        # update status label (kalau ada)
        def update_status(state):
            ui.statusLens.setText("UV Lens: ON" if state else "UV Lens: OFF")
            ui.statusLens.setProperty("state", "on" if state else "off")
            ui.statusLens.style().polish(ui.statusLens)

        main_window.uv_button.toggled.connect(update_status)

        # main_window.uv_button.toggled.connect(
        #     # lambda state: main_window.publish_uv_lens(state)
        # )
