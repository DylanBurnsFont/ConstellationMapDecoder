# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'braille_decoder.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QSpacerItem,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_BrailleDecoderWindow(object):
    def setupUi(self, BrailleDecoderWindow):
        if not BrailleDecoderWindow.objectName():
            BrailleDecoderWindow.setObjectName(u"BrailleDecoderWindow")
        BrailleDecoderWindow.resize(460, 480)
        self.centralwidget = QWidget(BrailleDecoderWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_main = QVBoxLayout(self.centralwidget)
        self.verticalLayout_main.setObjectName(u"verticalLayout_main")
        self.verticalLayout_main.setContentsMargins(16, 16, 16, 16)
        self.labelTitle = QLabel(self.centralwidget)
        self.labelTitle.setObjectName(u"labelTitle")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.labelTitle.setFont(font)

        self.verticalLayout_main.addWidget(self.labelTitle)

        self.groupBoxCells = QGroupBox(self.centralwidget)
        self.groupBoxCells.setObjectName(u"groupBoxCells")
        self.gridLayoutDots = QGridLayout(self.groupBoxCells)
        self.gridLayoutDots.setObjectName(u"gridLayoutDots")
        self.gridLayoutDots.setHorizontalSpacing(24)
        self.gridLayoutDots.setVerticalSpacing(12)
        self.chkL1Dot1 = QCheckBox(self.groupBoxCells)
        self.chkL1Dot1.setObjectName(u"chkL1Dot1")

        self.gridLayoutDots.addWidget(self.chkL1Dot1, 0, 0, 1, 1)

        self.chkL1Dot4 = QCheckBox(self.groupBoxCells)
        self.chkL1Dot4.setObjectName(u"chkL1Dot4")

        self.gridLayoutDots.addWidget(self.chkL1Dot4, 0, 1, 1, 1)

        self.chkL1Dot2 = QCheckBox(self.groupBoxCells)
        self.chkL1Dot2.setObjectName(u"chkL1Dot2")

        self.gridLayoutDots.addWidget(self.chkL1Dot2, 1, 0, 1, 1)

        self.chkL1Dot5 = QCheckBox(self.groupBoxCells)
        self.chkL1Dot5.setObjectName(u"chkL1Dot5")

        self.gridLayoutDots.addWidget(self.chkL1Dot5, 1, 1, 1, 1)

        self.chkL1Dot3 = QCheckBox(self.groupBoxCells)
        self.chkL1Dot3.setObjectName(u"chkL1Dot3")

        self.gridLayoutDots.addWidget(self.chkL1Dot3, 2, 0, 1, 1)

        self.chkL1Dot6 = QCheckBox(self.groupBoxCells)
        self.chkL1Dot6.setObjectName(u"chkL1Dot6")

        self.gridLayoutDots.addWidget(self.chkL1Dot6, 2, 1, 1, 1)

        self.spacerBetweenCells0 = QSpacerItem(30, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayoutDots.addItem(self.spacerBetweenCells0, 0, 2, 1, 1)

        self.chkL2Dot1 = QCheckBox(self.groupBoxCells)
        self.chkL2Dot1.setObjectName(u"chkL2Dot1")

        self.gridLayoutDots.addWidget(self.chkL2Dot1, 0, 3, 1, 1)

        self.chkL2Dot4 = QCheckBox(self.groupBoxCells)
        self.chkL2Dot4.setObjectName(u"chkL2Dot4")

        self.gridLayoutDots.addWidget(self.chkL2Dot4, 0, 4, 1, 1)

        self.chkL2Dot2 = QCheckBox(self.groupBoxCells)
        self.chkL2Dot2.setObjectName(u"chkL2Dot2")

        self.gridLayoutDots.addWidget(self.chkL2Dot2, 1, 3, 1, 1)

        self.chkL2Dot5 = QCheckBox(self.groupBoxCells)
        self.chkL2Dot5.setObjectName(u"chkL2Dot5")

        self.gridLayoutDots.addWidget(self.chkL2Dot5, 1, 4, 1, 1)

        self.chkL2Dot3 = QCheckBox(self.groupBoxCells)
        self.chkL2Dot3.setObjectName(u"chkL2Dot3")

        self.gridLayoutDots.addWidget(self.chkL2Dot3, 2, 3, 1, 1)

        self.chkL2Dot6 = QCheckBox(self.groupBoxCells)
        self.chkL2Dot6.setObjectName(u"chkL2Dot6")

        self.gridLayoutDots.addWidget(self.chkL2Dot6, 2, 4, 1, 1)


        self.verticalLayout_main.addWidget(self.groupBoxCells)

        self.horizontalLayout_labels = QHBoxLayout()
        self.horizontalLayout_labels.setObjectName(u"horizontalLayout_labels")
        self.labelCell1Tag = QLabel(self.centralwidget)
        self.labelCell1Tag.setObjectName(u"labelCell1Tag")
        self.labelCell1Tag.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_labels.addWidget(self.labelCell1Tag)

        self.labelCell2Tag = QLabel(self.centralwidget)
        self.labelCell2Tag.setObjectName(u"labelCell2Tag")
        self.labelCell2Tag.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_labels.addWidget(self.labelCell2Tag)


        self.verticalLayout_main.addLayout(self.horizontalLayout_labels)

        self.horizontalLayout_actions = QHBoxLayout()
        self.horizontalLayout_actions.setObjectName(u"horizontalLayout_actions")
        self.btnDecode = QPushButton(self.centralwidget)
        self.btnDecode.setObjectName(u"btnDecode")

        self.horizontalLayout_actions.addWidget(self.btnDecode)

        self.btnClear = QPushButton(self.centralwidget)
        self.btnClear.setObjectName(u"btnClear")

        self.horizontalLayout_actions.addWidget(self.btnClear)


        self.verticalLayout_main.addLayout(self.horizontalLayout_actions)

        self.labelOutputTitle = QLabel(self.centralwidget)
        self.labelOutputTitle.setObjectName(u"labelOutputTitle")
        font1 = QFont()
        font1.setBold(True)
        self.labelOutputTitle.setFont(font1)

        self.verticalLayout_main.addWidget(self.labelOutputTitle)

        self.lineEditOutput = QLineEdit(self.centralwidget)
        self.lineEditOutput.setObjectName(u"lineEditOutput")
        self.lineEditOutput.setReadOnly(True)
        self.lineEditOutput.setAlignment(Qt.AlignCenter)
        self.lineEditOutput.setMinimumSize(QSize(120, 0))
        font2 = QFont()
        font2.setPointSize(20)
        self.lineEditOutput.setFont(font2)
        self.lineEditOutput.setMaxLength(3)

        self.verticalLayout_main.addWidget(self.lineEditOutput)

        self.labelStatus = QLabel(self.centralwidget)
        self.labelStatus.setObjectName(u"labelStatus")
        self.labelStatus.setStyleSheet(u"color: gray;")

        self.verticalLayout_main.addWidget(self.labelStatus)

        BrailleDecoderWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(BrailleDecoderWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 460, 22))
        BrailleDecoderWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(BrailleDecoderWindow)
        self.statusbar.setObjectName(u"statusbar")
        BrailleDecoderWindow.setStatusBar(self.statusbar)

        self.retranslateUi(BrailleDecoderWindow)

        QMetaObject.connectSlotsByName(BrailleDecoderWindow)
    # setupUi

    def retranslateUi(self, BrailleDecoderWindow):
        BrailleDecoderWindow.setWindowTitle(QCoreApplication.translate("BrailleDecoderWindow", u"Braille Decoder (2 Letters)", None))
        self.labelTitle.setText(QCoreApplication.translate("BrailleDecoderWindow", u"Braille Input \u2014 2/3 Letters", None))
        self.groupBoxCells.setTitle(QCoreApplication.translate("BrailleDecoderWindow", u"Dot Pattern (4 columns \u00d7 3 rows = 2 cells)", None))
        self.chkL1Dot1.setText(QCoreApplication.translate("BrailleDecoderWindow", u"1", None))
        self.chkL1Dot4.setText(QCoreApplication.translate("BrailleDecoderWindow", u"4", None))
        self.chkL1Dot2.setText(QCoreApplication.translate("BrailleDecoderWindow", u"2", None))
        self.chkL1Dot5.setText(QCoreApplication.translate("BrailleDecoderWindow", u"5", None))
        self.chkL1Dot3.setText(QCoreApplication.translate("BrailleDecoderWindow", u"3", None))
        self.chkL1Dot6.setText(QCoreApplication.translate("BrailleDecoderWindow", u"6", None))
        self.chkL2Dot1.setText(QCoreApplication.translate("BrailleDecoderWindow", u"1", None))
        self.chkL2Dot4.setText(QCoreApplication.translate("BrailleDecoderWindow", u"4", None))
        self.chkL2Dot2.setText(QCoreApplication.translate("BrailleDecoderWindow", u"2", None))
        self.chkL2Dot5.setText(QCoreApplication.translate("BrailleDecoderWindow", u"5", None))
        self.chkL2Dot3.setText(QCoreApplication.translate("BrailleDecoderWindow", u"3", None))
        self.chkL2Dot6.setText(QCoreApplication.translate("BrailleDecoderWindow", u"6", None))
        self.labelCell1Tag.setText(QCoreApplication.translate("BrailleDecoderWindow", u"Letter 1", None))
        self.labelCell2Tag.setText(QCoreApplication.translate("BrailleDecoderWindow", u"Letter 2", None))
        self.btnDecode.setText(QCoreApplication.translate("BrailleDecoderWindow", u"Decode", None))
        self.btnClear.setText(QCoreApplication.translate("BrailleDecoderWindow", u"Clear", None))
        self.labelOutputTitle.setText(QCoreApplication.translate("BrailleDecoderWindow", u"Decoded Output (up to 3 letters)", None))
        self.labelStatus.setText(QCoreApplication.translate("BrailleDecoderWindow", u"Ready", None))
    # retranslateUi

