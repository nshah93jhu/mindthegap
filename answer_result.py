from PyQt5.QtCore import pyqtSignal

from PyQt5 import QtCore, QtGui, QtWidgets
from main_window import Ui_Dialog
# This class is responsible for setting up the UI for the answer result dialog.
class UiAnswerResultDialog(object):
    # This function sets up the UI for the answer result dialog, including labels 
    # for the result, score and round, team logo, and a button for proceeding to 
    # the next turn.
    def setup_Ui(self, answerResultDialog):
        answerResultDialog.setObjectName("answerResultDialog")
        answerResultDialog.resize(493, 341)
        answerResultDialog.setStyleSheet("background-color: rgb(179, 215, 255);")
        self.result = QtWidgets.QLabel(answerResultDialog)
        self.result.setGeometry(QtCore.QRect(130, 90, 221, 121))
        self.result.setStyleSheet("background-color: rgba(255, 255, 0, 100);")
        self.result.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.result.setObjectName("result")
        self.scoreAndRound = QtWidgets.QLabel(answerResultDialog)
        self.scoreAndRound.setGeometry(QtCore.QRect(340, 30, 111, 31))
        self.scoreAndRound.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.scoreAndRound.setObjectName("scoreAndRound")
        self.teamLogo = QtWidgets.QLabel(answerResultDialog)
        self.teamLogo.setGeometry(QtCore.QRect(20, 30, 71, 31))
        self.teamLogo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.teamLogo.setObjectName("teamLogo")
        self.nextTurn = QtWidgets.QPushButton(answerResultDialog)
        self.nextTurn.setGeometry(QtCore.QRect(180, 240, 121, 51))
        self.nextTurn.setObjectName("nextTurn")
        self.header = QtWidgets.QLabel(answerResultDialog)
        self.header.setGeometry(QtCore.QRect(170, 30, 111, 31))
        self.header.setLayoutDirection(QtCore.Qt.LayoutDirection.LeftToRight)
        self.header.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.header.setObjectName("header")
        self.retranslate_Ui(answerResultDialog)
        QtCore.QMetaObject.connectSlotsByName(answerResultDialog)

    # This function sets the text for the various labels and buttons in the answer result dialog.
    def retranslate_Ui(self, answerResultDialog):
        _translate = QtCore.QCoreApplication.translate
        answerResultDialog.setWindowTitle(_translate("answerResultDialog", "Answer Result"))
        self.result.setText(_translate("answerResultDialog", "Correct or Incorrect +100 or -100"))
        self.scoreAndRound.setText(_translate("answerResultDialog", "score and round"))
        self.teamLogo.setText(_translate("answerResultDialog", "Team logo"))
        self.nextTurn.setText(_translate("answerResultDialog", "Next turn→"))
        self.header.setText(_translate("answerResultDialog", "Result"))


