from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_QuestionPromptDialog(object):
    def setupUi(self, QuestionPromptDialog):
        QuestionPromptDialog.setObjectName("QuestionPromptDialog")
        QuestionPromptDialog.resize(634, 434)
        QuestionPromptDialog.setStyleSheet("background-color: rgb(179, 215, 255);\n"
"")
        self.question = QtWidgets.QLabel(QuestionPromptDialog)
        self.question.setGeometry(QtCore.QRect(30, 120, 321, 171))
        self.question.setStyleSheet("background-color: rgba(255, 255, 0, 100);")
        self.question.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.question.setFrameShadow(QtWidgets.QFrame.Shadow.Plain)
        self.question.setLineWidth(2)
        self.question.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.question.setObjectName("question")
        self.choice1 = QtWidgets.QPushButton(QuestionPromptDialog)
        self.choice1.setGeometry(QtCore.QRect(420, 110, 141, 71))
        self.choice1.setObjectName("choice1")
        self.choice2 = QtWidgets.QPushButton(QuestionPromptDialog)
        self.choice2.setGeometry(QtCore.QRect(420, 190, 141, 71))
        self.choice2.setObjectName("choice2")
        self.choice3 = QtWidgets.QPushButton(QuestionPromptDialog)
        self.choice3.setGeometry(QtCore.QRect(420, 270, 141, 71))
        self.choice3.setObjectName("choice3")
        self.player_info = QtWidgets.QLabel(QuestionPromptDialog)
        self.player_info.setGeometry(QtCore.QRect(110, 30, 351, 41))
        self.player_info.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.player_info.setObjectName("player_info")
        self.team_logo = QtWidgets.QLabel(QuestionPromptDialog)
        self.team_logo.setGeometry(QtCore.QRect(10, 30, 71, 41))
        self.team_logo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.team_logo.setObjectName("team_logo")
        self.score_and_round = QtWidgets.QLabel(QuestionPromptDialog)
        self.score_and_round.setGeometry(QtCore.QRect(490, 30, 111, 41))
        self.score_and_round.setObjectName("score_and_round")
        self.timer = QtWidgets.QLabel(QuestionPromptDialog)
        self.timer.setGeometry(QtCore.QRect(30, 340, 101, 41))
        self.timer.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.timer.setObjectName("timer")

        self.retranslateUi(QuestionPromptDialog)
        QtCore.QMetaObject.connectSlotsByName(QuestionPromptDialog)

    def retranslateUi(self, QuestionPromptDialog):
        _translate = QtCore.QCoreApplication.translate
        QuestionPromptDialog.setWindowTitle(_translate("QuestionPromptDialog", "Question"))
        self.question.setText(_translate("QuestionPromptDialog", "add question:"))
        self.choice1.setText(_translate("QuestionPromptDialog", "add choice 1 here"))
        self.choice2.setText(_translate("QuestionPromptDialog", "add choice 2 here"))
        self.choice3.setText(_translate("QuestionPromptDialog", "add choice 3 here"))
        self.player_info.setText(_translate("QuestionPromptDialog", "player X + category Y"))
        self.team_logo.setText(_translate("QuestionPromptDialog", "team logo"))
        self.score_and_round.setText(_translate("QuestionPromptDialog", "score and round"))
        self.timer.setText(_translate("QuestionPromptDialog", "add timer"))

