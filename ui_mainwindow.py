# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pduGUcNyM.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QMainWindow, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1024, 600)
        MainWindow.setMinimumSize(QSize(1024, 600))
        MainWindow.setMaximumSize(QSize(1024, 600))
        MainWindow.setStyleSheet(u"/* ================= ROOT ================= */\n"
"QMainWindow {\n"
"    background-color: #f2effc;   /* ungu sangat terang tapi hidup */\n"
"    color: #2b2545;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"/* ================= MAIN APP BG ================= */\n"
"#bgApp {\n"
"    background-color: #e6e1f4;   /* ungu soft tapi lebih nyala */\n"
"    border-radius: 12px;\n"
"}\n"
"\n"
"/* ================= TITLE BAR ================= */\n"
"#titleFrame {\n"
"    background-color: #d3caf0;   /* ungu header lebih tegas */\n"
"    border-top-left-radius: 12px;\n"
"    border-top-right-radius: 12px;\n"
"    border-bottom: 1px solid #b9aedc;\n"
"}\n"
"\n"
"/* ================= TITLE TEXT ================= */\n"
"#titleFrame QLabel {\n"
"    color: #2b2545;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"\n"
"\n"
"/* ================= CONTENT ================= */\n"
"#contentFrame {\n"
"    background-color: #e6e1f4;   /* sama dengan bgApp biar nyatu */\n"
"}\n"
"\n"
"/* ================= BOTTO"
                        "M BAR ================= */\n"
"#bottomBar {\n"
"    background-color: #d3caf0;   /* senada titleFrame */\n"
"    border-bottom-left-radius: 12px;\n"
"    border-bottom-right-radius: 12px;\n"
"    border-top: 1px solid #b9aedc;\n"
"}\n"
"\n"
"\n"
"\n"
"/* ================= BOTTOM TEXT ================= */\n"
"#bottomBar QLabel {\n"
"    font-size: 8pt;\n"
"    color: #4f4870;\n"
"}\n"
"")
        self.styleSheet = QWidget(MainWindow)
        self.styleSheet.setObjectName(u"styleSheet")
        self.styleSheet.setMinimumSize(QSize(1024, 600))
        self.styleSheet.setMaximumSize(QSize(1024, 600))
        self.styleSheet.setStyleSheet(u"/* ================= ROOT ================= */\n"
"QMainWindow {\n"
"    background-color: #FFF2E0;   /* WARNA UTAMA */\n"
"    color: #2E2E2E;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"/* ================= MAIN APP BG ================= */\n"
"#bgApp {\n"
"    background-color: #0d0d1a;   /* tetap warna utama */\n"
"    border-radius: 12px;\n"
"}\n"
"\n"
"/* ================= TITLE BAR ================= */\n"
"#titleFrame {\n"
"    background-color: #C0C9EE;   /* light accent */\n"
"    border-top-left-radius: 12px;\n"
"    border-top-right-radius: 12px;\n"
"    border-bottom: 1px solid #A2AADB;\n"
"}\n"
"\n"
"/* ================= TITLE TEXT ================= */\n"
"#titleFrame QLabel {\n"
"    color: #2E2E2E;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"/* ================= CONTENT ================= */\n"
"#contentFrame {\n"
"    background-color: #191b34;   /* WARNA UTAMA */\n"
"}\n"
"\n"
"/* ================= BOTTOM BAR ================= */\n"
"#bottomBar {\n"
"    background-co"
                        "lor: #C0C9EE;   /* light accent */\n"
"    border-bottom-left-radius: 12px;\n"
"    border-bottom-right-radius: 12px;\n"
"    border-top: 1px solid #A2AADB;\n"
"}\n"
"\n"
"/* ================= BOTTOM TEXT ================= */\n"
"#bottomBar QLabel {\n"
"    font-size: 8pt;\n"
"    color: #4A4A6A;\n"
"}\n"
"")
        self.verticalLayout_2 = QVBoxLayout(self.styleSheet)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.bgApp = QFrame(self.styleSheet)
        self.bgApp.setObjectName(u"bgApp")
        self.bgApp.setFrameShape(QFrame.Shape.NoFrame)
        self.bgApp.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.bgApp)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.titleFrame = QFrame(self.bgApp)
        self.titleFrame.setObjectName(u"titleFrame")
        self.titleFrame.setMinimumSize(QSize(0, 45))
        self.titleFrame.setMaximumSize(QSize(16777215, 45))
        self.titleFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.titleFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.titleFrame)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.leftBox = QFrame(self.titleFrame)
        self.leftBox.setObjectName(u"leftBox")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.leftBox.sizePolicy().hasHeightForWidth())
        self.leftBox.setSizePolicy(sizePolicy)
        self.leftBox.setFrameShape(QFrame.Shape.NoFrame)
        self.leftBox.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.leftBox)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, 6, -1, 6)
        self.clockInfo = QLabel(self.leftBox)
        self.clockInfo.setObjectName(u"clockInfo")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.clockInfo.sizePolicy().hasHeightForWidth())
        self.clockInfo.setSizePolicy(sizePolicy1)
        self.clockInfo.setMaximumSize(QSize(16777215, 45))
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(9)
        font.setWeight(QFont.Medium)
        font.setItalic(False)
        self.clockInfo.setFont(font)
        self.clockInfo.setStyleSheet(u"\n"
"/* Clock */\n"
"#clockInfo {\n"
"    color: #424874;     /* ungu lebih gelap & jelas */\n"
"    font-size: 9pt;\n"
"    font-weight: 500;\n"
"}")
        self.clockInfo.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.clockInfo)

        self.titleRightInfo = QLabel(self.leftBox)
        self.titleRightInfo.setObjectName(u"titleRightInfo")
        sizePolicy1.setHeightForWidth(self.titleRightInfo.sizePolicy().hasHeightForWidth())
        self.titleRightInfo.setSizePolicy(sizePolicy1)
        self.titleRightInfo.setMinimumSize(QSize(0, 0))
        self.titleRightInfo.setMaximumSize(QSize(16777215, 45))
        font1 = QFont()
        font1.setFamilies([u"Segoe UI"])
        font1.setPointSize(12)
        font1.setBold(True)
        font1.setItalic(False)
        self.titleRightInfo.setFont(font1)
        self.titleRightInfo.setStyleSheet(u"/* App Title */\n"
"#titleRightInfo {\n"
"    color: white;\n"
"    font-size: 12pt;\n"
"    font-weight: bold;\n"
"    background-color: #898AC4;   /* terracotta */\n"
"    border-radius: 6px;\n"
"}\n"
"")
        self.titleRightInfo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_3.addWidget(self.titleRightInfo)

        self.unusedFrame = QFrame(self.leftBox)
        self.unusedFrame.setObjectName(u"unusedFrame")
        self.unusedFrame.setMinimumSize(QSize(50, 0))
        self.unusedFrame.setMaximumSize(QSize(279, 16777215))
        self.unusedFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.unusedFrame.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_3.addWidget(self.unusedFrame)


        self.horizontalLayout_4.addWidget(self.leftBox)

        self.rightButtons = QFrame(self.titleFrame)
        self.rightButtons.setObjectName(u"rightButtons")
        self.rightButtons.setMinimumSize(QSize(0, 28))
        self.rightButtons.setFrameShape(QFrame.Shape.NoFrame)
        self.rightButtons.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.rightButtons)
        self.horizontalLayout_2.setSpacing(6)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(9, 9, 9, 9)
        self.minimizeAppBtn = QPushButton(self.rightButtons)
        self.minimizeAppBtn.setObjectName(u"minimizeAppBtn")
        self.minimizeAppBtn.setMinimumSize(QSize(22, 22))
        self.minimizeAppBtn.setMaximumSize(QSize(16777215, 16777215))
        self.minimizeAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.minimizeAppBtn.setStyleSheet(u"QPushButton#minimizeAppBtn {\n"
"    background-color: #9b8fdc;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"\n"
"    min-width: 22px;\n"
"    min-height: 22px;\n"
"\n"
"    color: white;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#minimizeAppBtn:hover {\n"
"    background-color: #afa5eb;\n"
"}\n"
"\n"
"QPushButton#minimizeAppBtn:pressed {\n"
"    background-color: #877ac9;\n"
"}\n"
"\n"
"\n"
"QToolTip {\n"
"    background-color: #3a3361;\n"
"    color: #f4f1fb;\n"
"    border: 1px solid #5b53a4;\n"
"    border-radius: 4px;\n"
"\n"
"    padding: 3px 6px;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 8pt;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")
        icon = QIcon()
        icon.addFile(u":/images/images/icon_minimize.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.minimizeAppBtn.setIcon(icon)
        self.minimizeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.minimizeAppBtn)

        self.closeAppBtn = QPushButton(self.rightButtons)
        self.closeAppBtn.setObjectName(u"closeAppBtn")
        self.closeAppBtn.setMinimumSize(QSize(22, 22))
        self.closeAppBtn.setMaximumSize(QSize(16777215, 16777215))
        self.closeAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.closeAppBtn.setStyleSheet(u"QPushButton#closeAppBtn {\n"
"    background-color: #e07a7a;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"\n"
"    min-width: 22px;\n"
"    min-height: 22px;\n"
"\n"
"    color: white;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#closeAppBtn:hover {\n"
"    background-color: #eb8c8c;\n"
"}\n"
"\n"
"QPushButton#closeAppBtn:pressed {\n"
"    background-color: #c96666;\n"
"}\n"
"\n"
"QPushButton#closeAppBtn QToolTip {\n"
"    background-color: #d94a4a;   /* MERAH jelas */\n"
"    color: #ffffff;\n"
"    border: 1px solid #b83838;\n"
"    border-radius: 4px;\n"
"\n"
"    padding: 3px 6px;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 8pt;\n"
"}\n"
"\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/images/images/icon_close.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.closeAppBtn.setIcon(icon1)
        self.closeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.closeAppBtn)


        self.horizontalLayout_4.addWidget(self.rightButtons)


        self.verticalLayout.addWidget(self.titleFrame)

        self.frameContent = QFrame(self.bgApp)
        self.frameContent.setObjectName(u"frameContent")
        self.frameContent.setFrameShape(QFrame.Shape.NoFrame)
        self.frameContent.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frameContent)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frameControl = QFrame(self.frameContent)
        self.frameControl.setObjectName(u"frameControl")
        self.frameControl.setMinimumSize(QSize(400, 0))
        self.frameControl.setMaximumSize(QSize(400, 16777215))
        self.frameControl.setFrameShape(QFrame.Shape.NoFrame)
        self.frameControl.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.frameControl)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.frame_12 = QFrame(self.frameControl)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setMaximumSize(QSize(16777215, 100))
        self.frame_12.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_12.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_10.setSpacing(0)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.frame_14 = QFrame(self.frame_12)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_14.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_10.addWidget(self.frame_14)

        self.frameStatus = QFrame(self.frame_12)
        self.frameStatus.setObjectName(u"frameStatus")
        self.frameStatus.setMinimumSize(QSize(250, 80))
        self.frameStatus.setMaximumSize(QSize(250, 80))
        self.frameStatus.setFrameShape(QFrame.Shape.NoFrame)
        self.frameStatus.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frameStatus)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.frame_6 = QFrame(self.frameStatus)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.frame_11 = QFrame(self.frame_6)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_11.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_7.addWidget(self.frame_11)

        self.titleStatus = QLabel(self.frame_6)
        self.titleStatus.setObjectName(u"titleStatus")
        sizePolicy1.setHeightForWidth(self.titleStatus.sizePolicy().hasHeightForWidth())
        self.titleStatus.setSizePolicy(sizePolicy1)
        self.titleStatus.setMinimumSize(QSize(120, 30))
        self.titleStatus.setMaximumSize(QSize(120, 30))
        font2 = QFont()
        font2.setFamilies([u"Segoe UI"])
        font2.setPointSize(11)
        font2.setBold(True)
        font2.setItalic(False)
        self.titleStatus.setFont(font2)
        self.titleStatus.setStyleSheet(u"/* Status Title */\n"
"#titleStatus {\n"
"    color: white;      \n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    background-color: #424874; /* ungu menyala lembut */\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.titleStatus.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.titleStatus)

        self.frame_10 = QFrame(self.frame_6)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_10.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_7.addWidget(self.frame_10)


        self.verticalLayout_5.addWidget(self.frame_6)

        self.frame_2 = QFrame(self.frameStatus)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.statusLens = QLabel(self.frame_2)
        self.statusLens.setObjectName(u"statusLens")
        sizePolicy1.setHeightForWidth(self.statusLens.sizePolicy().hasHeightForWidth())
        self.statusLens.setSizePolicy(sizePolicy1)
        self.statusLens.setMinimumSize(QSize(114, 23))
        self.statusLens.setMaximumSize(QSize(114, 23))
        font3 = QFont()
        font3.setFamilies([u"Segoe UI"])
        font3.setPointSize(10)
        font3.setBold(True)
        font3.setItalic(False)
        self.statusLens.setFont(font3)
        self.statusLens.setStyleSheet(u"QLabel#statusLens{\n"
"    font: bold 10pt \"Segoe UI\";\n"
"    color: white;\n"
"\n"
"    background-color: #CBD5E1;   /* default (abu netral) */\n"
"    border: 1px solid #94A3B8;\n"
"    border-radius: 4px;\n"
"\n"
"    padding: 2px 6px;\n"
"    min-height: 17px;\n"
"    max-width: 100px;\n"
"\n"
"    qproperty-alignment: AlignCenter;\n"
"}\n"
"\n"
"/* ===== AC ON ===== */\n"
"QLabel#statusLens[state=\"on\"] {\n"
"    background-color: #6FCF97;   /* hijau pastel tapi jelas */\n"
"    border-color: #27AE60;\n"
"}\n"
"\n"
"/* ===== AC OFF ===== */\n"
"QLabel#statusLens[state=\"off\"] {\n"
"    background-color: #EB5757;   /* merah pastel tegas */\n"
"    border-color: #C0392B;\n"
"}\n"
"")
        self.statusLens.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_9.addWidget(self.statusLens)

        self.statusPump = QLabel(self.frame_2)
        self.statusPump.setObjectName(u"statusPump")
        sizePolicy1.setHeightForWidth(self.statusPump.sizePolicy().hasHeightForWidth())
        self.statusPump.setSizePolicy(sizePolicy1)
        self.statusPump.setMinimumSize(QSize(114, 23))
        self.statusPump.setMaximumSize(QSize(114, 23))
        self.statusPump.setFont(font3)
        self.statusPump.setStyleSheet(u"QLabel#statusPump{\n"
"    font: bold 10pt \"Segoe UI\";\n"
"    color: white;\n"
"\n"
"    background-color: #CBD5E1;   /* default (abu netral) */\n"
"    border: 1px solid #94A3B8;\n"
"    border-radius: 4px;\n"
"\n"
"    padding: 2px 6px;\n"
"    min-height: 17px;\n"
"    max-width: 100px;\n"
"\n"
"    qproperty-alignment: AlignCenter;\n"
"}\n"
"\n"
"/* ===== AC ON ===== */\n"
"QLabel#statusPump[state=\"on\"] {\n"
"    background-color: #6FCF97;   /* hijau pastel tapi jelas */\n"
"    border-color: #27AE60;\n"
"}\n"
"\n"
"/* ===== AC OFF ===== */\n"
"QLabel#statusPump[state=\"off\"] {\n"
"    background-color: #EB5757;   /* merah pastel tegas */\n"
"    border-color: #C0392B;\n"
"}\n"
"")
        self.statusPump.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_9.addWidget(self.statusPump)


        self.verticalLayout_5.addWidget(self.frame_2)


        self.horizontalLayout_10.addWidget(self.frameStatus)

        self.frame_13 = QFrame(self.frame_12)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_13.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_10.addWidget(self.frame_13)


        self.verticalLayout_7.addWidget(self.frame_12)

        self.frame = QFrame(self.frameControl)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(0, 250))
        self.frame.setMaximumSize(QSize(16777215, 250))
        self.frame.setFrameShape(QFrame.Shape.NoFrame)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.frameXY = QFrame(self.frame)
        self.frameXY.setObjectName(u"frameXY")
        self.frameXY.setFrameShape(QFrame.Shape.NoFrame)
        self.frameXY.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frameXY)
        self.verticalLayout_3.setSpacing(10)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.frameXY)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.frame_4 = QFrame(self.frame_3)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_5.addWidget(self.frame_4)

        self.titlecustom1 = QLabel(self.frame_3)
        self.titlecustom1.setObjectName(u"titlecustom1")
        sizePolicy1.setHeightForWidth(self.titlecustom1.sizePolicy().hasHeightForWidth())
        self.titlecustom1.setSizePolicy(sizePolicy1)
        self.titlecustom1.setMinimumSize(QSize(120, 30))
        self.titlecustom1.setMaximumSize(QSize(120, 30))
        self.titlecustom1.setFont(font2)
        self.titlecustom1.setStyleSheet(u"\n"
"/* App Title (KeyBloom) */\n"
"#titlecustom1 {\n"
"    color: white;      \n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    background-color: #424874; /* ungu menyala lembut */\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.titlecustom1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_5.addWidget(self.titlecustom1)

        self.frame_5 = QFrame(self.frame_3)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_5.addWidget(self.frame_5)


        self.verticalLayout_3.addWidget(self.frame_3)

        self.gridXYaxis = QGridLayout()
        self.gridXYaxis.setSpacing(10)
        self.gridXYaxis.setObjectName(u"gridXYaxis")
        self.btn_axis_x_plus = QPushButton(self.frameXY)
        self.btn_axis_x_plus.setObjectName(u"btn_axis_x_plus")
        self.btn_axis_x_plus.setMinimumSize(QSize(75, 75))
        self.btn_axis_x_plus.setMaximumSize(QSize(75, 75))
        self.btn_axis_x_plus.setStyleSheet(u"QPushButton {\n"
"    background-color: #9E3B3B;\n"
"    border: 1.5px solid #832F2F;\n"
"    border-radius: 8px;\n"
"    color: #ffffff;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #B04C4C;\n"
"    border: 1.5px solid #6E2626;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #7F2E2E;\n"
"    border: 1.5px solid #5F2222;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #D8B1B1;\n"
"    color: #F6EDED;\n"
"    border: 1.5px solid #C29494;\n"
"}\n"
"")

        self.gridXYaxis.addWidget(self.btn_axis_x_plus, 0, 2, 2, 1)

        self.btn_axis_y_plus = QPushButton(self.frameXY)
        self.btn_axis_y_plus.setObjectName(u"btn_axis_y_plus")
        self.btn_axis_y_plus.setMinimumSize(QSize(75, 75))
        self.btn_axis_y_plus.setMaximumSize(QSize(75, 75))
        self.btn_axis_y_plus.setStyleSheet(u"QPushButton {\n"
"    background-color: #E9B63B;\n"
"    border: 1.5px solid #C99C2F;\n"
"    border-radius: 8px;\n"
"    color: #ffffff;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F0C55A;\n"
"    border: 1.5px solid #B88F2A;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #CFA12E;\n"
"    border: 1.5px solid #A88326;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #F3E2B3;\n"
"    color: #FFF8E6;\n"
"    border: 1.5px solid #E0CD96;\n"
"}\n"
"")

        self.gridXYaxis.addWidget(self.btn_axis_y_plus, 0, 1, 1, 1)

        self.btn_axis_x_min = QPushButton(self.frameXY)
        self.btn_axis_x_min.setObjectName(u"btn_axis_x_min")
        self.btn_axis_x_min.setMinimumSize(QSize(75, 75))
        self.btn_axis_x_min.setMaximumSize(QSize(75, 75))
        self.btn_axis_x_min.setStyleSheet(u"QPushButton {\n"
"    background-color: #9E3B3B;\n"
"    border: 1.5px solid #832F2F;\n"
"    border-radius: 8px;\n"
"    color: #ffffff;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #B04C4C;\n"
"    border: 1.5px solid #6E2626;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #7F2E2E;\n"
"    border: 1.5px solid #5F2222;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #D8B1B1;\n"
"    color: #F6EDED;\n"
"    border: 1.5px solid #C29494;\n"
"}\n"
"")

        self.gridXYaxis.addWidget(self.btn_axis_x_min, 0, 0, 2, 1)

        self.btn_axis_y_min = QPushButton(self.frameXY)
        self.btn_axis_y_min.setObjectName(u"btn_axis_y_min")
        self.btn_axis_y_min.setMinimumSize(QSize(75, 75))
        self.btn_axis_y_min.setMaximumSize(QSize(75, 75))
        self.btn_axis_y_min.setStyleSheet(u"QPushButton {\n"
"    background-color: #E9B63B;\n"
"    border: 1.5px solid #C99C2F;\n"
"    border-radius: 8px;\n"
"    color: #ffffff;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F0C55A;\n"
"    border: 1.5px solid #B88F2A;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #CFA12E;\n"
"    border: 1.5px solid #A88326;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #F3E2B3;\n"
"    color: #FFF8E6;\n"
"    border: 1.5px solid #E0CD96;\n"
"}\n"
"")

        self.gridXYaxis.addWidget(self.btn_axis_y_min, 1, 1, 1, 1)


        self.verticalLayout_3.addLayout(self.gridXYaxis)


        self.horizontalLayout_8.addWidget(self.frameXY)

        self.frameZ = QFrame(self.frame)
        self.frameZ.setObjectName(u"frameZ")
        self.frameZ.setFrameShape(QFrame.Shape.NoFrame)
        self.frameZ.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frameZ)
        self.verticalLayout_4.setSpacing(10)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.frame_7 = QFrame(self.frameZ)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_7.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.frame_8 = QFrame(self.frame_7)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_8.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_6.addWidget(self.frame_8)

        self.titlecustom5 = QLabel(self.frame_7)
        self.titlecustom5.setObjectName(u"titlecustom5")
        sizePolicy1.setHeightForWidth(self.titlecustom5.sizePolicy().hasHeightForWidth())
        self.titlecustom5.setSizePolicy(sizePolicy1)
        self.titlecustom5.setMinimumSize(QSize(100, 30))
        self.titlecustom5.setMaximumSize(QSize(120, 30))
        self.titlecustom5.setFont(font2)
        self.titlecustom5.setStyleSheet(u"\n"
"/* App Title (KeyBloom) */\n"
"#titlecustom5{\n"
"    color: white;      \n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    background-color: #424874; /* ungu menyala lembut */\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.titlecustom5.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_6.addWidget(self.titlecustom5)

        self.frame_9 = QFrame(self.frame_7)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_9.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_6.addWidget(self.frame_9)


        self.verticalLayout_4.addWidget(self.frame_7)

        self.gridZaxis = QGridLayout()
        self.gridZaxis.setSpacing(10)
        self.gridZaxis.setObjectName(u"gridZaxis")
        self.btn_axis_z_min = QPushButton(self.frameZ)
        self.btn_axis_z_min.setObjectName(u"btn_axis_z_min")
        self.btn_axis_z_min.setMinimumSize(QSize(75, 75))
        self.btn_axis_z_min.setMaximumSize(QSize(75, 75))
        self.btn_axis_z_min.setStyleSheet(u"QPushButton {\n"
"    background-color: #E9B63B;\n"
"    border: 1.5px solid #C99C2F;\n"
"    border-radius: 8px;\n"
"    color: #ffffff;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F0C55A;\n"
"    border: 1.5px solid #B88F2A;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #CFA12E;\n"
"    border: 1.5px solid #A88326;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #F3E2B3;\n"
"    color: #FFF8E6;\n"
"    border: 1.5px solid #E0CD96;\n"
"}\n"
"")

        self.gridZaxis.addWidget(self.btn_axis_z_min, 1, 0, 1, 1)

        self.btn_axis_z_plus = QPushButton(self.frameZ)
        self.btn_axis_z_plus.setObjectName(u"btn_axis_z_plus")
        self.btn_axis_z_plus.setMinimumSize(QSize(75, 75))
        self.btn_axis_z_plus.setMaximumSize(QSize(75, 75))
        self.btn_axis_z_plus.setStyleSheet(u"QPushButton {\n"
"    background-color: #E9B63B;\n"
"    border: 1.5px solid #C99C2F;\n"
"    border-radius: 8px;\n"
"    color: #ffffff;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F0C55A;\n"
"    border: 1.5px solid #B88F2A;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #CFA12E;\n"
"    border: 1.5px solid #A88326;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #F3E2B3;\n"
"    color: #FFF8E6;\n"
"    border: 1.5px solid #E0CD96;\n"
"}\n"
"")

        self.gridZaxis.addWidget(self.btn_axis_z_plus, 0, 0, 1, 1)


        self.verticalLayout_4.addLayout(self.gridZaxis)


        self.horizontalLayout_8.addWidget(self.frameZ)


        self.verticalLayout_7.addWidget(self.frame)

        self.frame_15 = QFrame(self.frameControl)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_15.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_15)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.layoutBottomButton = QGridLayout()
        self.layoutBottomButton.setSpacing(10)
        self.layoutBottomButton.setObjectName(u"layoutBottomButton")
        self.btn_zeroing = QPushButton(self.frame_15)
        self.btn_zeroing.setObjectName(u"btn_zeroing")
        self.btn_zeroing.setMinimumSize(QSize(130, 50))
        self.btn_zeroing.setMaximumSize(QSize(130, 50))
        self.btn_zeroing.setStyleSheet(u"/* ===== OPTION 1 : Default Profile Button ===== */\n"
"QPushButton {\n"
"    background-color: #A888B5;\n"
"    border: 2px solid #8f6fa0;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font: 12pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 5px 12px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #B296C1;\n"
"    border-color: #7f5f90;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #9675A5;\n"
"    border-color: #6e4f7f;\n"
"}\n"
"")

        self.layoutBottomButton.addWidget(self.btn_zeroing, 0, 0, 1, 1)

        self.btn_pump = QPushButton(self.frame_15)
        self.btn_pump.setObjectName(u"btn_pump")
        self.btn_pump.setMinimumSize(QSize(130, 50))
        self.btn_pump.setMaximumSize(QSize(130, 50))
        self.btn_pump.setStyleSheet(u"QPushButton {\n"
"    background-color: #637AB9;        /* biru keunguan elegan */\n"
"    border: 2px solid #5066A4;        /* sedikit lebih gelap untuk kontras */\n"
"    border-radius: 8px;\n"
"    color: white;                     /* teks putih biar jelas */\n"
"    font: 12pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 6px 14px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6F87C5;        /* sedikit lebih terang saat hover */\n"
"    border: 2px solid #4E61A0;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #5569A8;        /* sedikit lebih gelap saat ditekan */\n"
"    border: 2px solid #45568E;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #A8B4DA;        /* versi redup */\n"
"    color: #E8EBF7;\n"
"    border: 2px solid #96A4C8;\n"
"}\n"
"")

        self.layoutBottomButton.addWidget(self.btn_pump, 1, 1, 1, 1)

        self.btn_gotozero = QPushButton(self.frame_15)
        self.btn_gotozero.setObjectName(u"btn_gotozero")
        self.btn_gotozero.setMinimumSize(QSize(130, 50))
        self.btn_gotozero.setMaximumSize(QSize(130, 50))
        self.btn_gotozero.setStyleSheet(u"/* ===== OPTION : Blue Profile Button ===== */\n"
"QPushButton {\n"
"    background-color: #5A9CB5;\n"
"    border: 2px solid #4A879E;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font: 12pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 5px 12px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6AAAC2;\n"
"    border-color: #41778C;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #4E879E;\n"
"    border-color: #3A6A7C;\n"
"}\n"
"")

        self.layoutBottomButton.addWidget(self.btn_gotozero, 1, 0, 1, 1)

        self.frameUVlens = QFrame(self.frame_15)
        self.frameUVlens.setObjectName(u"frameUVlens")
        self.frameUVlens.setStyleSheet(u"#frameUVlens {\n"
"    border: 2px solid #898AC4;\n"
"    border-radius: 10px;\n"
"    background-color: transparent;\n"
"}\n"
"")
        self.frameUVlens.setFrameShape(QFrame.Shape.NoFrame)
        self.frameUVlens.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.frameUVlens)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.frame_19 = QFrame(self.frameUVlens)
        self.frame_19.setObjectName(u"frame_19")
        self.frame_19.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_19.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.frame_19)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.titleUVLens = QLabel(self.frame_19)
        self.titleUVLens.setObjectName(u"titleUVLens")
        sizePolicy1.setHeightForWidth(self.titleUVLens.sizePolicy().hasHeightForWidth())
        self.titleUVLens.setSizePolicy(sizePolicy1)
        self.titleUVLens.setMinimumSize(QSize(100, 30))
        self.titleUVLens.setMaximumSize(QSize(120, 30))
        self.titleUVLens.setFont(font2)
        self.titleUVLens.setStyleSheet(u"\n"
"/* App Title (KeyBloom) */\n"
"#titleUVLens{\n"
"    color: white;      \n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    background-color: #424874; /* ungu menyala lembut */\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.titleUVLens.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_11.addWidget(self.titleUVLens)


        self.verticalLayout_10.addWidget(self.frame_19)

        self.framebtnUVLens = QFrame(self.frameUVlens)
        self.framebtnUVLens.setObjectName(u"framebtnUVLens")
        self.framebtnUVLens.setMinimumSize(QSize(130, 50))
        self.framebtnUVLens.setMaximumSize(QSize(130, 50))
        self.framebtnUVLens.setFrameShape(QFrame.Shape.NoFrame)
        self.framebtnUVLens.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_10.addWidget(self.framebtnUVLens)


        self.layoutBottomButton.addWidget(self.frameUVlens, 0, 1, 1, 1)


        self.verticalLayout_6.addLayout(self.layoutBottomButton)


        self.verticalLayout_7.addWidget(self.frame_15)


        self.horizontalLayout.addWidget(self.frameControl)

        self.frameCameraLayout = QFrame(self.frameContent)
        self.frameCameraLayout.setObjectName(u"frameCameraLayout")
        self.frameCameraLayout.setFrameShape(QFrame.Shape.NoFrame)
        self.frameCameraLayout.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frameCameraLayout)
        self.verticalLayout_8.setSpacing(6)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(5, 5, 5, 5)
        self.frameMainCamera = QFrame(self.frameCameraLayout)
        self.frameMainCamera.setObjectName(u"frameMainCamera")
        self.frameMainCamera.setStyleSheet(u"#frameMainCamera {\n"
"    border: 2px solid #898AC4;\n"
"    border-radius: 10px;\n"
"    background-color: transparent;\n"
"}\n"
"")
        self.frameMainCamera.setFrameShape(QFrame.Shape.NoFrame)
        self.frameMainCamera.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frameMainCamera)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.cameraMain = QLabel(self.frameMainCamera)
        self.cameraMain.setObjectName(u"cameraMain")

        self.verticalLayout_9.addWidget(self.cameraMain)


        self.verticalLayout_8.addWidget(self.frameMainCamera)

        self.framebuttonCapture = QFrame(self.frameCameraLayout)
        self.framebuttonCapture.setObjectName(u"framebuttonCapture")
        self.framebuttonCapture.setMinimumSize(QSize(0, 40))
        self.framebuttonCapture.setMaximumSize(QSize(16777215, 40))
        self.framebuttonCapture.setFrameShape(QFrame.Shape.NoFrame)
        self.framebuttonCapture.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_12 = QHBoxLayout(self.framebuttonCapture)
        self.horizontalLayout_12.setSpacing(0)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.frame_17 = QFrame(self.framebuttonCapture)
        self.frame_17.setObjectName(u"frame_17")
        self.frame_17.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_17.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_14 = QHBoxLayout(self.frame_17)
        self.horizontalLayout_14.setSpacing(0)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(0, 0, -1, 0)
        self.btn_lens_plus = QPushButton(self.frame_17)
        self.btn_lens_plus.setObjectName(u"btn_lens_plus")
        self.btn_lens_plus.setMinimumSize(QSize(80, 35))
        self.btn_lens_plus.setMaximumSize(QSize(80, 35))
        self.btn_lens_plus.setStyleSheet(u"QPushButton {\n"
"    background-color: #7FB7E6;       /* pastel biru lembut */\n"
"    border: 1.5px solid #6AA3D6;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font: 12pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #90C4ED;\n"
"    border: 1.5px solid #5E97CC;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #6BA6D6;\n"
"    border: 1.5px solid #558DBF;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #CFE3F5;\n"
"    color: #EEF6FC;\n"
"    border: 1.5px solid #B6D4EE;\n"
"}\n"
"")

        self.horizontalLayout_14.addWidget(self.btn_lens_plus)

        self.btn_lens_min = QPushButton(self.frame_17)
        self.btn_lens_min.setObjectName(u"btn_lens_min")
        self.btn_lens_min.setMinimumSize(QSize(80, 35))
        self.btn_lens_min.setMaximumSize(QSize(80, 35))
        self.btn_lens_min.setStyleSheet(u"QPushButton {\n"
"    background-color: #B9A7D8;       /* pastel ungu lembut */\n"
"    border: 1.5px solid #A492C8;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font: 12pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #C6B6E2;\n"
"    border: 1.5px solid #9584B8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #A593C8;\n"
"    border: 1.5px solid #8775AA;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #E3DAF0;\n"
"    color: #F6F2FB;\n"
"    border: 1.5px solid #CFC2E4;\n"
"}\n"
"")

        self.horizontalLayout_14.addWidget(self.btn_lens_min)


        self.horizontalLayout_12.addWidget(self.frame_17)

        self.btn_capture = QPushButton(self.framebuttonCapture)
        self.btn_capture.setObjectName(u"btn_capture")
        self.btn_capture.setMinimumSize(QSize(130, 35))
        self.btn_capture.setMaximumSize(QSize(130, 35))
        self.btn_capture.setStyleSheet(u"QPushButton {\n"
"    background-color: #58B368;       /* hijau lembut tapi hidup */\n"
"    border: 1.5px solid #4A9A59;     /* diperkecil dari 2px */\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font: 12pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;               /* lebih ramping, teks tetap lega */\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #68C179;\n"
"    border: 1.5px solid #3E874D;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #4C9957;\n"
"    border: 1.5px solid #3A7A44;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #A7D9B0;\n"
"    color: #EAF6EC;\n"
"    border: 1.5px solid #8BC59A;\n"
"}\n"
"")

        self.horizontalLayout_12.addWidget(self.btn_capture)

        self.frame_18 = QFrame(self.framebuttonCapture)
        self.frame_18.setObjectName(u"frame_18")
        self.frame_18.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_18.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_13 = QHBoxLayout(self.frame_18)
        self.horizontalLayout_13.setSpacing(0)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.btn_shutdown = QPushButton(self.frame_18)
        self.btn_shutdown.setObjectName(u"btn_shutdown")
        self.btn_shutdown.setMinimumSize(QSize(130, 35))
        self.btn_shutdown.setMaximumSize(QSize(130, 35))
        self.btn_shutdown.setStyleSheet(u"QPushButton {\n"
"    background-color: #9E3B3B;\n"
"    border: 1.5px solid #832F2F;\n"
"    border-radius: 8px;\n"
"    color: #ffffff;\n"
"    font: 10pt \"Segoe UI\";\n"
"    font-weight: bold;\n"
"    padding: 4px 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #B04C4C;\n"
"    border: 1.5px solid #6E2626;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #7F2E2E;\n"
"    border: 1.5px solid #5F2222;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #D8B1B1;\n"
"    color: #F6EDED;\n"
"    border: 1.5px solid #C29494;\n"
"}\n"
"")

        self.horizontalLayout_13.addWidget(self.btn_shutdown)


        self.horizontalLayout_12.addWidget(self.frame_18)


        self.verticalLayout_8.addWidget(self.framebuttonCapture)


        self.horizontalLayout.addWidget(self.frameCameraLayout)


        self.verticalLayout.addWidget(self.frameContent)

        self.bottomBar = QFrame(self.bgApp)
        self.bottomBar.setObjectName(u"bottomBar")
        self.bottomBar.setMinimumSize(QSize(0, 15))
        self.bottomBar.setMaximumSize(QSize(16777215, 15))
        font4 = QFont()
        font4.setPointSize(9)
        self.bottomBar.setFont(font4)
        self.bottomBar.setFrameShape(QFrame.Shape.NoFrame)
        self.bottomBar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_11 = QHBoxLayout(self.bottomBar)
        self.horizontalLayout_11.setSpacing(0)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(9, 0, 0, 2)
        self.creditsLabel = QLabel(self.bottomBar)
        self.creditsLabel.setObjectName(u"creditsLabel")
        self.creditsLabel.setMaximumSize(QSize(16777215, 16))
        font5 = QFont()
        font5.setFamilies([u"Segoe UI"])
        font5.setPointSize(8)
        font5.setBold(False)
        font5.setItalic(False)
        self.creditsLabel.setFont(font5)
        self.creditsLabel.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_11.addWidget(self.creditsLabel)

        self.version = QLabel(self.bottomBar)
        self.version.setObjectName(u"version")
        self.version.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_11.addWidget(self.version)

        self.frame_size_grip = QFrame(self.bottomBar)
        self.frame_size_grip.setObjectName(u"frame_size_grip")
        self.frame_size_grip.setMinimumSize(QSize(20, 0))
        self.frame_size_grip.setMaximumSize(QSize(20, 16777215))
        self.frame_size_grip.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_size_grip.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_11.addWidget(self.frame_size_grip)


        self.verticalLayout.addWidget(self.bottomBar)


        self.verticalLayout_2.addWidget(self.bgApp)

        MainWindow.setCentralWidget(self.styleSheet)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.clockInfo.setText(QCoreApplication.translate("MainWindow", u"Friday, 22 August 2025 | 18:22:25", None))
        self.titleRightInfo.setText(QCoreApplication.translate("MainWindow", u"Cutting Image Analysis System", None))
#if QT_CONFIG(tooltip)
        self.minimizeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Minimize", None))
#endif // QT_CONFIG(tooltip)
        self.minimizeAppBtn.setText("")
#if QT_CONFIG(tooltip)
        self.closeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Close", None))
#endif // QT_CONFIG(tooltip)
        self.closeAppBtn.setText("")
        self.titleStatus.setText(QCoreApplication.translate("MainWindow", u"Status", None))
        self.statusLens.setText(QCoreApplication.translate("MainWindow", u"UV Lens: On/Off", None))
        self.statusPump.setText(QCoreApplication.translate("MainWindow", u"Pump: On/Off", None))
        self.titlecustom1.setText(QCoreApplication.translate("MainWindow", u"X and Y Axis", None))
        self.btn_axis_x_plus.setText(QCoreApplication.translate("MainWindow", u"Right", None))
        self.btn_axis_y_plus.setText(QCoreApplication.translate("MainWindow", u"Up", None))
        self.btn_axis_x_min.setText(QCoreApplication.translate("MainWindow", u"Left", None))
        self.btn_axis_y_min.setText(QCoreApplication.translate("MainWindow", u"Down", None))
        self.titlecustom5.setText(QCoreApplication.translate("MainWindow", u"Z Axis", None))
        self.btn_axis_z_min.setText(QCoreApplication.translate("MainWindow", u"Down", None))
        self.btn_axis_z_plus.setText(QCoreApplication.translate("MainWindow", u"Up", None))
        self.btn_zeroing.setText(QCoreApplication.translate("MainWindow", u"Zeroing", None))
        self.btn_pump.setText(QCoreApplication.translate("MainWindow", u"Pump", None))
        self.btn_gotozero.setText(QCoreApplication.translate("MainWindow", u"Go to Zero", None))
        self.titleUVLens.setText(QCoreApplication.translate("MainWindow", u"UV Lens", None))
        self.cameraMain.setText("")
        self.btn_lens_plus.setText(QCoreApplication.translate("MainWindow", u"Lens +", None))
        self.btn_lens_min.setText(QCoreApplication.translate("MainWindow", u"Lens -", None))
        self.btn_capture.setText(QCoreApplication.translate("MainWindow", u"Capture", None))
        self.btn_shutdown.setText(QCoreApplication.translate("MainWindow", u"Shutdown", None))
        self.creditsLabel.setText(QCoreApplication.translate("MainWindow", u"By: UGM X PDU - 2026 -", None))
        self.version.setText(QCoreApplication.translate("MainWindow", u"v1.0", None))
    # retranslateUi

