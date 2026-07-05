from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_AnswerResultDialog(object):
    def setupUi(self, AnswerResultDialog):
        AnswerResultDialog.setObjectName("AnswerResultDialog")
        AnswerResultDialog.resize(493, 341)
        AnswerResultDialog.setStyleSheet("background-color: rgb(179, 215, 255);")
        self.result = QtWidgets.QLabel(AnswerResultDialog)
        self.result.setGeometry(QtCore.QRect(130, 90, 221, 121))
        self.result.setStyleSheet("background-color: rgba(255, 255, 0, 100);")
        self.result.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.result.setObjectName("result")
        self.score_and_round = QtWidgets.QLabel(AnswerResultDialog)
        self.score_and_round.setGeometry(QtCore.QRect(340, 30, 111, 31))
        self.score_and_round.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.score_and_round.setObjectName("score_and_round")
        self.team_logo = QtWidgets.QLabel(AnswerResultDialog)
        self.team_logo.setGeometry(QtCore.QRect(20, 30, 71, 31))
        self.team_logo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.team_logo.setObjectName("team_logo")
        self.next_turn = QtWidgets.QPushButton(AnswerResultDialog)
        self.next_turn.setGeometry(QtCore.QRect(180, 240, 121, 51))
        self.next_turn.setObjectName("next_turn")
        self.header = QtWidgets.QLabel(AnswerResultDialog)
        self.header.setGeometry(QtCore.QRect(170, 30, 111, 31))
        self.header.setLayoutDirection(QtCore.Qt.LayoutDirection.LeftToRight)
        self.header.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.header.setObjectName("header")

        self.retranslateUi(AnswerResultDialog)
        QtCore.QMetaObject.connectSlotsByName(AnswerResultDialog)

    def retranslateUi(self, AnswerResultDialog):
        _translate = QtCore.QCoreApplication.translate
        AnswerResultDialog.setWindowTitle(_translate("AnswerResultDialog", "Answer Result"))
        self.result.setText(_translate("AnswerResultDialog", "Correct or Incorrect +100 or -100"))
        self.score_and_round.setText(_translate("AnswerResultDialog", "score and round"))
        self.team_logo.setText(_translate("AnswerResultDialog", "Team logo"))
        self.next_turn.setText(_translate("AnswerResultDialog", "Next turn→"))
        self.header.setText(_translate("AnswerResultDialog", "Result"))


