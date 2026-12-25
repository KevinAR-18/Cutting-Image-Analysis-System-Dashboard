import sys, random, os, cv2, serial, time, threading, socket
from datetime import datetime

from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import (
    QCoreApplication, QPropertyAnimation, QDate, QDateTime, QMetaObject,
    QObject, QPoint, QRect, QSize, QTime, QTimer, QUrl, Qt, QEvent, QStandardPaths
)

from PySide6.QtGui import (
    QBrush, QColor, QConicalGradient, QCursor, QFont, QFontDatabase,
    QIcon, QKeySequence, QLinearGradient, QPalette, QPainter,
    QPixmap, QRadialGradient, QImage
)

from PySide6.QtWidgets import *
from PySide6.QtGui import QIntValidator, QDoubleValidator


# ================= GPIO & HARDWARE =================
from gpiozero import OutputDevice, LED

# ===== PCA9685 / I2C =====
import board
import busio
from adafruit_pca9685 import PCA9685

# ======================= KONFIGURASI =======================
SERIAL_PORT = "/dev/ttyUSB0"
SERIAL_BAUD = 115200

CAPTURE_DIR = "capture"

# ===== ULN2003 =====
IN1 = OutputDevice(14)
IN2 = OutputDevice(15)
IN3 = OutputDevice(9)
IN4 = OutputDevice(10)
ULN_PINS = [IN1, IN2, IN3, IN4]
ULN_DELAY = 0.002

# ===== PUMP =====
PUMP_PIN = 18

# ===== SERVO PCA9685 =====
SERVO_CH = 0
SERVO_OFF_ANGLE = 0
SERVO_ON_ANGLE  = 90


# Import UI hasil Qt Designer
from ui_mainwindow import Ui_MainWindow
from ui_functions import UIFunctions
from uv_setup import UVSetup


# ================= DATE =================
class Date:
    def update_time(self, label: QLabel):
        current_time = QDateTime.currentDateTime()
        time_text = current_time.toString("HH:mm")
        date_text = current_time.toString("dddd, dd MMMM yyyy")
        label.setText(
            QCoreApplication.translate(
                "MainWindow",
                f"{time_text} - {date_text}",
                None
            )
        )


# ================= MAIN WINDOW =================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # ===== SETUP UI (BASELINE) =====
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Method untuk inisialisasi GUI
        self.initUI()
        
        self.ui.btn_shutdown.clicked.connect(self.shutdown_system)

        # UV setup (JANGAN DIHAPUS)
        UVSetup.setup(self.ui, self)
        # === HUBUNGKAN UV BUTTON KE SERVO ===
        self.uv_button.toggled.connect(self.on_uv_toggled)
        
        # ===== SET CREDITS + IP ADDRESS =====
        ip = self.get_ip_address()
        self.ui.creditsLabel.setText(
            f"By: UGM X PDU - 2026 ~ IP Address: {ip}"
        )

        # ================= SERIAL (ADD) =================
        try:
            self.ser = serial.Serial(SERIAL_PORT, SERIAL_BAUD, timeout=0.1)
            time.sleep(2)
        except:
            self.ser = None

        # ================= PUMP (ADD) =================
        self.pump = LED(PUMP_PIN)
        self.pump.off()
        self.set_status(self.ui.statusPump, "off")

        # ================= SERVO (ADD) =================
        self.i2c = busio.I2C(board.SCL, board.SDA)
        self.pca = PCA9685(self.i2c)
        self.pca.frequency = 50
        self.servo_state = False  # OFF awal
        self.set_servo_angle(SERVO_OFF_ANGLE)
        self.set_status(self.ui.statusLens, "off")

        # ================= ULN2003 (ADD) =================
        self.uln_running = False
        self.step_sequence = [
            [1,0,0,0],
            [0,1,0,0],
            [0,0,1,0],
            [0,0,0,1],
        ]

        # ================= CAMERA SETUP (EXTENDED, BASE NAME SAME) =================
        self.cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
        self.last_frame = None

        self.camera_timer = QTimer(self)
        self.camera_timer.timeout.connect(self.update_camera_frame)
        self.camera_timer.start(30)

        self.ui.cameraMain.setScaledContents(True)
        self.ui.btn_capture.clicked.connect(self.capture_image)

        # ================= AXIS X/Y/Z (ADD) =================
        self.bind_axis(self.ui.btn_axis_x_plus, "x+")
        self.bind_axis(self.ui.btn_axis_x_min,  "x-")
        self.bind_axis(self.ui.btn_axis_y_plus, "y+")
        self.bind_axis(self.ui.btn_axis_y_min,  "y-")
        self.bind_axis(self.ui.btn_axis_z_plus, "z+")
        self.bind_axis(self.ui.btn_axis_z_min,  "z-")

        # ================= LENS ± (ULN HOLD) =================
        self.ui.btn_lens_plus.pressed.connect(lambda: self.uln_start(1))
        self.ui.btn_lens_plus.released.connect(self.uln_stop)
        self.ui.btn_lens_min.pressed.connect(lambda: self.uln_start(-1))
        self.ui.btn_lens_min.released.connect(self.uln_stop)

        # ================= PUMP HOLD =================
        self.ui.btn_pump.pressed.connect(self.pump_on)
        self.ui.btn_pump.released.connect(self.pump_off)

        # ================= ROOT & BODY LAYOUT (BASELINE) =================
        for w in [self.ui.styleSheet, self.ui.bgApp]:
            w.setContentsMargins(0, 0, 0, 0)
            if w.layout():
                w.layout().setContentsMargins(0, 0, 0, 0)
                w.layout().setSpacing(0)

        # ================= WINDOW SETTINGS (BASELINE) =================
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setAttribute(Qt.WA_TranslucentBackground, True)

        # ================= DATE & CLOCK (BASELINE) =================
        self.date_helper = Date()
        self.timer = QTimer(self)
        self.timer.timeout.connect(
            lambda: self.date_helper.update_time(self.ui.clockInfo)
        )
        self.timer.start(1000)

        # ================= UI FUNCTIONS (BASELINE) =================
        self.ui_functions = UIFunctions(self)
        self.ui.minimizeAppBtn.clicked.connect(self.showMinimized)
        self.ui.closeAppBtn.clicked.connect(self.close)

        # DRAG TITLE BAR
        self.ui.titleFrame.mousePressEvent = self.ui_functions.mouse_press
        self.ui.titleFrame.mouseMoveEvent = self.ui_functions.mouse_move
        self.ui.titleFrame.mouseDoubleClickEvent = self.ui_functions.mouse_double_click

        # SHOW WINDOW
        self.show()

    # ================= initUI (BASELINE – TIDAK DIHAPUS) =================
    def initUI(self):
        self.setWindowTitle("Cutting Image Analysis System Dashboard")

    # ================= resource_path (BASELINE) =================
    def resource_path(self, relative_path):
        base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    # ================= CAMERA FRAME (BASE NAME SAMA) =================
    def update_camera_frame(self):
        if not self.cap.isOpened():
            return

        ret, frame = self.cap.read()
        if not ret:
            return

        # SIMPAN FRAME ASLI
        self.last_frame = frame.copy()

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (480, 360))

        h, w, ch = frame.shape
        bytes_per_line = ch * w

        qimg = QImage(
            frame.data,
            w,
            h,
            bytes_per_line,
            QImage.Format_RGB888
        )

        self.ui.cameraMain.setPixmap(QPixmap.fromImage(qimg))

    # ================= CAPTURE IMAGE (ADD) =================
    def capture_image(self):
        if self.last_frame is None:
            return
        os.makedirs(CAPTURE_DIR, exist_ok=True)
        name = datetime.now().strftime("capture_%Y%m%d_%H%M%S.jpg")
        cv2.imwrite(os.path.join(CAPTURE_DIR, name), self.last_frame)

    # ================= AXIS SERIAL =================
    def bind_axis(self, btn, axis):
        btn.pressed.connect(lambda: self.send_serial(f"{axis}_on"))
        btn.released.connect(lambda: self.send_serial(f"{axis[0]}_off"))

    def send_serial(self, cmd):
        if self.ser and self.ser.is_open:
            self.ser.write((cmd + "\n").encode())

    # ================= ULN MOTOR =================
    def uln_run(self, direction):
        seq = self.step_sequence if direction == 1 else list(reversed(self.step_sequence))
        while self.uln_running:
            for step in seq:
                for pin, val in zip(ULN_PINS, step):
                    pin.value = val
                time.sleep(ULN_DELAY)
                if not self.uln_running:
                    break
        for p in ULN_PINS:
            p.off()

    def uln_start(self, direction):
        if self.uln_running:
            return
        self.uln_running = True
        threading.Thread(
            target=self.uln_run,
            args=(direction,),
            daemon=True
        ).start()

    def uln_stop(self):
        self.uln_running = False

    # ================= SERVO =================
    def set_servo_angle(self, angle):
        pulse = 500 + (angle / 180) * 2000
        duty = int((pulse / 20000) * 65535)
        self.pca.channels[SERVO_CH].duty_cycle = duty

    # ================= PUMP =================
    def pump_on(self):
        self.pump.on()
        self.set_status(self.ui.statusPump, "on")

    def pump_off(self):
        self.pump.off()
        self.set_status(self.ui.statusPump, "off")

    # ================= STATUS HELPER =================
    def set_status(self, label, state):
        label.setProperty("state", state)
        label.style().unpolish(label)
        label.style().polish(label)

    # ================= CLOSE EVENT (BASELINE EXTENDED) =================
    def closeEvent(self, event):
        if hasattr(self, "camera_timer"):
            self.camera_timer.stop()

        if hasattr(self, "cap") and self.cap.isOpened():
            self.cap.release()

        self.uln_running = False
        self.pump.off()
        self.set_servo_angle(SERVO_OFF_ANGLE)

        if self.ser:
            self.ser.close()

        self.pca.deinit()
        event.accept()
        
    def on_uv_toggled(self, state: bool):
        """
        Pengganti toggle_uv_lens versi Tkinter
        Dipicu oleh ServoButton.toggled(bool)
        """
        self.servo_state = state

        if state:
            self.set_servo_angle(SERVO_ON_ANGLE)
        else:
            self.set_servo_angle(SERVO_OFF_ANGLE)

        
    def shutdown_system(self):
        reply = QMessageBox.question(
            self,
            "Shutdown",
            "Yakin ingin mematikan Raspberry Pi?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.close()   # memicu closeEvent → cleanup aman
            os.system("sudo shutdown now")

    def get_ip_address(self):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "-"


# ================= RUN APP =================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
