from PyQt5.QtCore import pyqtSignal

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_Dialog(object):
    def setup_Ui(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(1268, 355)
        Dialog.setStyleSheet("QMainWindow, QWidget {\n"
"    background-color: rgb(197, 217, 236);\n"
"}\n"
"\n"
"/* Default all buttons to the mid-blue money style */\n"
"QPushButton {\n"
"   /* background-color:  rgb(56, 108, 186);*/\n"
"    /*background-color: rgb(0, 133, 199);*/\n"
"    /*color: rgb(255, 214, 74);*/\n"
"    color: rgb(18, 43, 102);\n"
"    border: 2px solid rgb(44, 102, 184);\n"
"    border-radius: 8px;\n"
"    font: 700 16pt \"Trebuchet MS\";\n"
"}\n"
"\n"
"/* Category row darker than money row */\n"
"#category1, #category2, #category3, #category4, #category5, #category6 {\n"
"    background-color: rgb(22, 66, 160);\n"
"    color: rgb(197, 217, 236);\n"
"    border-color: rgb(36, 86, 190);\n"
"}\n"
"\n"
"/* Keep spin yellow */\n"
"#spin_button {\n"
"    background-color: rgb(245, 205, 0);\n"
"    color: rgb(18, 43, 102);\n"
"    border: 2px solid rgb(214, 171, 0);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(79, 136, 214);\n"
"}\n"
"#category1:hover, #category2:hover, #category3:hover, #category4:hover, #category5:hover, #category6:hover {\n"
"    background-color: rgb(31, 78, 176);\n"
"}")
        self.spin_button = QtWidgets.QPushButton(Dialog)
        self.spin_button.setGeometry(QtCore.QRect(70, 290, 141, 51))
        font = QtGui.QFont()
        font.setFamily("Trebuchet MS")
        font.setPointSize(16)
        font.setBold(True)
        font.setItalic(False)
        font.setWeight(87)
        self.spin_button.setFont(font)
        self.spin_button.setObjectName("spin_button")
        self.spin_label = QtWidgets.QLabel(Dialog)
        self.spin_label.setGeometry(QtCore.QRect(50, 160, 181, 51))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.spin_label.setFont(font)
        self.spin_label.setText("")
        self.spin_label.setAlignment(QtCore.Qt.AlignCenter)
        self.spin_label.setObjectName("spin_label")
        self.category1 = QtWidgets.QPushButton(Dialog)
        self.category1.setGeometry(QtCore.QRect(280, 30, 150, 60))
        self.category1.setObjectName("category1")
        self.c1_200_button = QtWidgets.QPushButton(Dialog)
        self.c1_200_button.setGeometry(QtCore.QRect(280, 100, 150, 40))
        self.c1_200_button.setObjectName("c1_200_button")
        self.c1_400_button = QtWidgets.QPushButton(Dialog)
        self.c1_400_button.setGeometry(QtCore.QRect(280, 150, 150, 40))
        self.c1_400_button.setObjectName("c1_400_button")
        self.c1_600_button = QtWidgets.QPushButton(Dialog)
        self.c1_600_button.setGeometry(QtCore.QRect(280, 200, 150, 40))
        self.c1_600_button.setObjectName("c1_600_button")
        self.c1_800_button = QtWidgets.QPushButton(Dialog)
        self.c1_800_button.setGeometry(QtCore.QRect(280, 250, 150, 40))
        self.c1_800_button.setObjectName("c1_800_button")
        self.c1_1000_button = QtWidgets.QPushButton(Dialog)
        self.c1_1000_button.setGeometry(QtCore.QRect(280, 300, 150, 40))
        self.c1_1000_button.setObjectName("c1_1000_button")
        self.category2 = QtWidgets.QPushButton(Dialog)
        self.category2.setGeometry(QtCore.QRect(440, 30, 150, 60))
        self.category2.setObjectName("category2")
        self.category3 = QtWidgets.QPushButton(Dialog)
        self.category3.setGeometry(QtCore.QRect(600, 30, 150, 60))
        self.category3.setObjectName("category3")
        self.category4 = QtWidgets.QPushButton(Dialog)
        self.category4.setGeometry(QtCore.QRect(760, 30, 150, 60))
        self.category4.setObjectName("category4")
        self.category5 = QtWidgets.QPushButton(Dialog)
        self.category5.setGeometry(QtCore.QRect(920, 30, 150, 60))
        self.category5.setObjectName("category5")
        self.category6 = QtWidgets.QPushButton(Dialog)
        self.category6.setGeometry(QtCore.QRect(1080, 30, 150, 60))
        self.category6.setObjectName("category6")
        self.c2_200_button = QtWidgets.QPushButton(Dialog)
        self.c2_200_button.setGeometry(QtCore.QRect(440, 100, 150, 40))
        self.c2_200_button.setObjectName("c2_200_button")
        self.c3_200_button = QtWidgets.QPushButton(Dialog)
        self.c3_200_button.setGeometry(QtCore.QRect(600, 100, 150, 40))
        self.c3_200_button.setObjectName("c3_200_button")
        self.c4_200_button = QtWidgets.QPushButton(Dialog)
        self.c4_200_button.setGeometry(QtCore.QRect(760, 100, 150, 40))
        self.c4_200_button.setObjectName("c4_200_button")
        self.c5_200_button = QtWidgets.QPushButton(Dialog)
        self.c5_200_button.setGeometry(QtCore.QRect(920, 100, 150, 40))
        self.c5_200_button.setObjectName("c5_200_button")
        self.c6_200_button = QtWidgets.QPushButton(Dialog)
        self.c6_200_button.setGeometry(QtCore.QRect(1080, 100, 150, 40))
        self.c6_200_button.setObjectName("c6_200_button")
        self.c2_400_button = QtWidgets.QPushButton(Dialog)
        self.c2_400_button.setGeometry(QtCore.QRect(440, 150, 150, 40))
        self.c2_400_button.setObjectName("c2_400_button")
        self.c3_400_button = QtWidgets.QPushButton(Dialog)
        self.c3_400_button.setGeometry(QtCore.QRect(600, 150, 150, 40))
        self.c3_400_button.setObjectName("c3_400_button")
        self.c4_400_button = QtWidgets.QPushButton(Dialog)
        self.c4_400_button.setGeometry(QtCore.QRect(760, 150, 150, 40))
        self.c4_400_button.setObjectName("c4_400_button")
        self.c5_400_button = QtWidgets.QPushButton(Dialog)
        self.c5_400_button.setGeometry(QtCore.QRect(920, 150, 150, 40))
        self.c5_400_button.setObjectName("c5_400_button")
        self.c6_400_button = QtWidgets.QPushButton(Dialog)
        self.c6_400_button.setGeometry(QtCore.QRect(1080, 150, 150, 40))
        self.c6_400_button.setObjectName("c6_400_button")
        self.c2_600_button = QtWidgets.QPushButton(Dialog)
        self.c2_600_button.setGeometry(QtCore.QRect(440, 200, 150, 40))
        self.c2_600_button.setObjectName("c2_600_button")
        self.c3_600_button = QtWidgets.QPushButton(Dialog)
        self.c3_600_button.setGeometry(QtCore.QRect(600, 200, 150, 40))
        self.c3_600_button.setObjectName("c3_600_button")
        self.c2_800_button = QtWidgets.QPushButton(Dialog)
        self.c2_800_button.setGeometry(QtCore.QRect(440, 250, 150, 40))
        self.c2_800_button.setObjectName("c2_800_button")
        self.c2_1000_button = QtWidgets.QPushButton(Dialog)
        self.c2_1000_button.setGeometry(QtCore.QRect(440, 300, 150, 40))
        self.c2_1000_button.setObjectName("c2_1000_button")
        self.c4_600_button = QtWidgets.QPushButton(Dialog)
        self.c4_600_button.setGeometry(QtCore.QRect(760, 200, 150, 40))
        self.c4_600_button.setObjectName("c4_600_button")
        self.c5_600_button = QtWidgets.QPushButton(Dialog)
        self.c5_600_button.setGeometry(QtCore.QRect(920, 200, 150, 40))
        self.c5_600_button.setObjectName("c5_600_button")
        self.c6_600_button = QtWidgets.QPushButton(Dialog)
        self.c6_600_button.setGeometry(QtCore.QRect(1080, 200, 150, 40))
        self.c6_600_button.setObjectName("c6_600_button")
        self.c3_800_button = QtWidgets.QPushButton(Dialog)
        self.c3_800_button.setGeometry(QtCore.QRect(600, 250, 150, 40))
        self.c3_800_button.setObjectName("c3_800_button")
        self.c4_800_button = QtWidgets.QPushButton(Dialog)
        self.c4_800_button.setGeometry(QtCore.QRect(760, 250, 150, 40))
        self.c4_800_button.setObjectName("c4_800_button")
        self.c5_800_button = QtWidgets.QPushButton(Dialog)
        self.c5_800_button.setGeometry(QtCore.QRect(920, 250, 150, 40))
        self.c5_800_button.setObjectName("c5_800_button")
        self.c6_800_button = QtWidgets.QPushButton(Dialog)
        self.c6_800_button.setGeometry(QtCore.QRect(1080, 250, 150, 40))
        self.c6_800_button.setObjectName("c6_800_button")
        self.c3_1000_button = QtWidgets.QPushButton(Dialog)
        self.c3_1000_button.setGeometry(QtCore.QRect(600, 300, 150, 40))
        self.c3_1000_button.setObjectName("c3_1000_button")
        self.c4_1000_button = QtWidgets.QPushButton(Dialog)
        self.c4_1000_button.setGeometry(QtCore.QRect(760, 300, 150, 40))
        self.c4_1000_button.setObjectName("c4_1000_button")
        self.c5_1000_button = QtWidgets.QPushButton(Dialog)
        self.c5_1000_button.setGeometry(QtCore.QRect(920, 300, 150, 40))
        self.c5_1000_button.setObjectName("c5_1000_button")
        self.c6_1000_button = QtWidgets.QPushButton(Dialog)
        self.c6_1000_button.setGeometry(QtCore.QRect(1080, 300, 150, 40))
        self.c6_1000_button.setObjectName("c6_1000_button")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Main Window"))
        self.spin_button.setText(_translate("Dialog", "Spin"))
        self.category1.setText(_translate("Dialog", "Category 1"))
        self.c1_200_button.setText(_translate("Dialog", "$200"))
        self.c1_400_button.setText(_translate("Dialog", "$400"))
        self.c1_600_button.setText(_translate("Dialog", "$600"))
        self.c1_800_button.setText(_translate("Dialog", "$800"))
        self.c1_1000_button.setText(_translate("Dialog", "$1000"))
        self.category2.setText(_translate("Dialog", "Category 2"))
        self.category3.setText(_translate("Dialog", "Category 3"))
        self.category4.setText(_translate("Dialog", "Category 4"))
        self.category5.setText(_translate("Dialog", "Category 5"))
        self.category6.setText(_translate("Dialog", "Category 6"))
        self.c2_200_button.setText(_translate("Dialog", "$200"))
        self.c3_200_button.setText(_translate("Dialog", "$200"))
        self.c4_200_button.setText(_translate("Dialog", "$200"))
        self.c5_200_button.setText(_translate("Dialog", "$200"))
        self.c6_200_button.setText(_translate("Dialog", "$200"))
        self.c2_400_button.setText(_translate("Dialog", "$400"))
        self.c3_400_button.setText(_translate("Dialog", "$400"))
        self.c4_400_button.setText(_translate("Dialog", "$400"))
        self.c5_400_button.setText(_translate("Dialog", "$400"))
        self.c6_400_button.setText(_translate("Dialog", "$400"))
        self.c2_600_button.setText(_translate("Dialog", "$600"))
        self.c3_600_button.setText(_translate("Dialog", "$600"))
        self.c2_800_button.setText(_translate("Dialog", "$800"))
        self.c2_1000_button.setText(_translate("Dialog", "$1000"))
        self.c4_600_button.setText(_translate("Dialog", "$600"))
        self.c5_600_button.setText(_translate("Dialog", "$600"))
        self.c6_600_button.setText(_translate("Dialog", "$600"))
        self.c3_800_button.setText(_translate("Dialog", "$800"))
        self.c4_800_button.setText(_translate("Dialog", "$800"))
        self.c5_800_button.setText(_translate("Dialog", "$800"))
        self.c6_800_button.setText(_translate("Dialog", "$800"))
        self.c3_1000_button.setText(_translate("Dialog", "$1000"))
        self.c4_1000_button.setText(_translate("Dialog", "$1000"))
        self.c5_1000_button.setText(_translate("Dialog", "$1000"))
        self.c6_1000_button.setText(_translate("Dialog", "$1000"))

# if __name__ == "__main__":
#     import sys
#     app = QtWidgets.QApplication(sys.argv)
#     Dialog = QtWidgets.QDialog()
#     ui = Ui_Dialog()
#     ui.setupUi(Dialog)
#     Dialog.show()
#     sys.exit(app.exec_())