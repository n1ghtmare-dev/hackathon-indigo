# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QLabel, QMainWindow, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(774, 400)
        MainWindow.setMinimumSize(QSize(720, 400))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setMinimumSize(QSize(720, 0))
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setMaximumSize(QSize(250, 16777215))
        self.frame.setFrameShape(QFrame.Shape.NoFrame)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setSpacing(2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.frame)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.frame_3)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(17)
        self.label.setFont(font)

        self.horizontalLayout_2.addWidget(self.label)

        self.btn_select_folder = QPushButton(self.frame_3)
        self.btn_select_folder.setObjectName(u"btn_select_folder")
        self.btn_select_folder.setMinimumSize(QSize(0, 35))
        self.btn_select_folder.setMaximumSize(QSize(16777215, 12414143))
        self.btn_select_folder.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.btn_select_folder)

        self.btn_load_files = QPushButton(self.frame_3)
        self.btn_load_files.setObjectName(u"btn_load_files")
        self.btn_load_files.setMinimumSize(QSize(0, 35))
        self.btn_load_files.setMaximumSize(QSize(16777215, 12414143))
        self.btn_load_files.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.btn_load_files)


        self.verticalLayout.addWidget(self.frame_3)

        self.scrollAreaFiles = QScrollArea(self.frame)
        self.scrollAreaFiles.setObjectName(u"scrollAreaFiles")
        self.scrollAreaFiles.setMinimumSize(QSize(100, 0))
        self.scrollAreaFiles.setMaximumSize(QSize(12414124, 16777215))
        self.scrollAreaFiles.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.scrollAreaFiles.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 248, 337))
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.scrollAreaFiles.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout.addWidget(self.scrollAreaFiles)


        self.horizontalLayout.addWidget(self.frame)

        self.frame_2 = QFrame(self.centralwidget)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMinimumSize(QSize(300, 35))
        self.frame_2.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.image_frame = QFrame(self.frame_2)
        self.image_frame.setObjectName(u"image_frame")
        self.image_frame.setMinimumSize(QSize(330, 0))
        self.image_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.image_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.image_frame)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.image_label = QLabel(self.image_frame)
        self.image_label.setObjectName(u"image_label")
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_4.addWidget(self.image_label)


        self.verticalLayout_3.addWidget(self.image_frame)

        self.tools_frame = QFrame(self.frame_2)
        self.tools_frame.setObjectName(u"tools_frame")
        self.tools_frame.setMaximumSize(QSize(16777215, 70))
        self.tools_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.tools_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.tools_frame)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_objects = QLabel(self.tools_frame)
        self.label_objects.setObjectName(u"label_objects")

        self.horizontalLayout_3.addWidget(self.label_objects)

        self.horizontalSpacer = QSpacerItem(237, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer)


        self.verticalLayout_3.addWidget(self.tools_frame)


        self.horizontalLayout.addWidget(self.frame_2)

        self.frame_4 = QFrame(self.centralwidget)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setMinimumSize(QSize(100, 0))
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_4)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.cbox_models = QComboBox(self.frame_4)
        self.cbox_models.addItem("")
        self.cbox_models.setObjectName(u"cbox_models")

        self.verticalLayout_4.addWidget(self.cbox_models)

        self.btn_save = QPushButton(self.frame_4)
        self.btn_save.setObjectName(u"btn_save")

        self.verticalLayout_4.addWidget(self.btn_save)

        self.btn_show = QPushButton(self.frame_4)
        self.btn_show.setObjectName(u"btn_show")

        self.verticalLayout_4.addWidget(self.btn_show)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)


        self.horizontalLayout.addWidget(self.frame_4)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u0439\u043b\u044b", None))
        self.btn_select_folder.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c", None))
        self.btn_load_files.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.image_label.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0431\u0435\u0440\u0438\u0442\u0435 \u0438\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435", None))
        self.label_objects.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u044a\u0435\u043a\u0442\u043e\u0432:", None))
        self.cbox_models.setItemText(0, QCoreApplication.translate("MainWindow", u"\u041c\u043e\u0434\u0435\u043b\u044c", None))

        self.btn_save.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.btn_show.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043e\u0431\u0440\u0430\u0437\u0438\u0442\u044c", None))
    # retranslateUi

