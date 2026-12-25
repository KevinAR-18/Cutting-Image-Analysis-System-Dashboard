import sys,random,os, cv2
from PySide6 import QtCore, QtGui, QtWidgets
from PySide6.QtCore import (
    QCoreApplication, QPropertyAnimation, QDate, QDateTime, QMetaObject,
    QObject, QPoint, QRect, QSize, QTime, QTimer, QUrl, Qt, QEvent, QStandardPaths
)

from PySide6.QtGui import (
    QBrush, QColor, QConicalGradient, QCursor, QFont, QFontDatabase,
    QIcon, QKeySequence, QLinearGradient, QPalette, QPainter,
    QPixmap, QRadialGradient
)

from PySide6.QtWidgets import *
from PySide6.QtGui import QIntValidator, QDoubleValidator, QImage, QPixmap




# Import UI hasil Qt Designer
from ui_mainwindow import Ui_MainWindow
from ui_functions import UIFunctions
from uv_setup import UVSetup

# Class untuk mengatur Hari dan Waktu
class Date:
    def update_time(self, label: QLabel):
        current_time = QDateTime.currentDateTime()

        time_text = current_time.toString("HH:mm")
        date_text = current_time.toString("dddd, dd MMMM yyyy")

        label.setText(QCoreApplication.translate("MainWindow", f"{time_text} - {date_text}", None))
        
# Main Window
class MainWindow(QMainWindow): 
    def __init__(self):
        super().__init__()

        # SETUP UI
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Method untuk inisialisasi GUI yang saat aplikasi berjalan.
        self.initUI()
        
        UVSetup.setup(self.ui, self)
        
                # ================= CAMERA SETUP =================
        self.cap = cv2.VideoCapture(0)

        self.camera_timer = QTimer(self)
        self.camera_timer.timeout.connect(self.update_camera_frame)
        self.camera_timer.start(30)  # ~30 FPS

        # QLabel camera
        self.ui.cameraMain.setScaledContents(True)


        # ROOT & BODY LAYOUT
        for w in [self.ui.styleSheet, self.ui.bgApp]:
            w.setContentsMargins(0, 0, 0, 0)
            if w.layout():
                w.layout().setContentsMargins(0, 0, 0, 0)
                w.layout().setSpacing(0)

        # WINDOW SETTINGS (FRAMELESS)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setAttribute(Qt.WA_TranslucentBackground, True)

        # DATE & CLOCK TIMER
        self.date_helper = Date()
        self.timer = QTimer(self)
        self.timer.timeout.connect(
            lambda: self.date_helper.update_time(self.ui.clockInfo)
        )
        self.timer.start(1000)

        # UI FUNCTIONS & WINDOW BUTTONS
        self.ui_functions = UIFunctions(self)

        self.ui.minimizeAppBtn.clicked.connect(self.showMinimized)
        self.ui.closeAppBtn.clicked.connect(self.close)
        self.ui_functions.toggle_max_restore

        # DRAG TITLE BAR
        self.ui.titleFrame.mousePressEvent = self.ui_functions.mouse_press
        self.ui.titleFrame.mouseMoveEvent = self.ui_functions.mouse_move
        self.ui.titleFrame.mouseDoubleClickEvent = (
            self.ui_functions.mouse_double_click
        )

        # SHOW WINDOW
        self.show()
        
    def initUI(self):
        """Pengaturan Awal GUI"""
        # Mengatur Judul Aplikasi
        self.setWindowTitle("PDU Dashboard")
        
    
        # # Mengatur Icon Aplikasi
        # pixmap = QPixmap(self.resource_path("icon\\logoecolab.ico"))
        # icon = QIcon(pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        # self.setWindowIcon(icon)
        
    def resource_path(self, relative_path):
        """ Mengonversi path relatif menjadi path absolut. 
        Berguna untuk memastikan file dapat ditemukan dari 
        direktori aplikasi saat ini.
        """
        base_path = os.path.abspath(".")  # Mengatur ke directory saat ini. 
        return os.path.join(base_path, relative_path)
    
    def update_camera_frame(self):
        if not self.cap.isOpened():
            return

        ret, frame = self.cap.read()
        if not ret:
            return

        # BGR → RGB
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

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
    
    def closeEvent(self, event):
        if hasattr(self, "camera_timer"):
            self.camera_timer.stop()

        if hasattr(self, "cap") and self.cap.isOpened():
            self.cap.release()

        event.accept()


        
                
# Run Application Mantap Sekali 
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
