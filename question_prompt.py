from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import pyqtSignal
from answer_result import UiAnswerResultDialog
# This class is responsible for setting up the UI for the question prompt dialog.
class UiQuestionPromptDialog(object):
    # This function sets up the UI for the question prompt dialog, 
    # including labels for the question, player info, team logo, 
    # score and round, and a timer. It also includes buttons for the 
    # three answer choices.
    def setup_Ui(self, questionPromptDialog):
        questionPromptDialog.setObjectName("questionPromptDialog")
        questionPromptDialog.resize(634, 434)
        questionPromptDialog.setStyleSheet("background-color: rgb(179, 215, 255);\n"
        "")
        self.question = QtWidgets.QLabel(questionPromptDialog)
        self.question.setGeometry(QtCore.QRect(30, 120, 321, 171))
        self.question.setStyleSheet("background-color: rgba(255, 255, 0, 100);")
        self.question.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        self.question.setFrameShadow(QtWidgets.QFrame.Shadow.Plain)
        self.question.setLineWidth(2)
        self.question.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.question.setObjectName("question")
        self.choice1 = QtWidgets.QPushButton(questionPromptDialog)
        self.choice1.setGeometry(QtCore.QRect(420, 110, 141, 71))
        self.choice1.setObjectName("choice1")
        self.choice2 = QtWidgets.QPushButton(questionPromptDialog)
        self.choice2.setGeometry(QtCore.QRect(420, 190, 141, 71))
        self.choice2.setObjectName("choice2")
        self.choice3 = QtWidgets.QPushButton(questionPromptDialog)
        self.choice3.setGeometry(QtCore.QRect(420, 270, 141, 71))
        self.choice3.setObjectName("choice3")
        self.playerInfo = QtWidgets.QLabel(questionPromptDialog)
        self.playerInfo.setGeometry(QtCore.QRect(110, 30, 351, 41))
        self.playerInfo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.playerInfo.setObjectName("playerInfo")
        self.teamLogo = QtWidgets.QLabel(questionPromptDialog)
        self.teamLogo.setGeometry(QtCore.QRect(10, 30, 71, 41))
        self.teamLogo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.teamLogo.setObjectName("teamLogo")
        self.scoreAndRound = QtWidgets.QLabel(questionPromptDialog)
        self.scoreAndRound.setGeometry(QtCore.QRect(490, 30, 111, 41))
        self.scoreAndRound.setObjectName("scoreAndRound")
        self.timer = QtWidgets.QLabel(questionPromptDialog)
        self.timer.setGeometry(QtCore.QRect(30, 340, 101, 41))
        self.timer.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.timer.setObjectName("timer")
        self.retranslate_Ui(questionPromptDialog)
        QtCore.QMetaObject.connectSlotsByName(questionPromptDialog)

    # This function sets the text for the various labels and buttons in the question prompt dialog.
    def retranslate_Ui(self, questionPromptDialog):
        _translate = QtCore.QCoreApplication.translate
        questionPromptDialog.setWindowTitle(_translate("questionPromptDialog", "Question"))
        self.question.setText(_translate("questionPromptDialog", "add question:"))
        self.choice1.setText(_translate("questionPromptDialog", "add choice 1 here"))
        self.choice2.setText(_translate("questionPromptDialog", "add choice 2 here"))
        self.choice3.setText(_translate("questionPromptDialog", "add choice 3 here"))
        self.playerInfo.setText(_translate("questionPromptDialog", "player X + category Y"))
        self.teamLogo.setText(_translate("questionPromptDialog", "team logo"))
        self.scoreAndRound.setText(_translate("questionPromptDialog", "score and round"))
        self.timer.setText(_translate("questionPromptDialog", "add timer"))

