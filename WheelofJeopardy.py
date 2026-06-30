from PyQt6.QtWidgets import QApplication, QWidget, QMainWindow, QGraphicsView
from PyQt6 import uic
import sys
from random import random

wheelSectors = ["Category1", "Category2", "Category3", "Category4", "Category5", "Category6", "Lose Turn", "Free Turn", "Bankrupt", "Player's Choice", "Opponents' Choice"]

# Display the UI developed in QTDesigner
app = QApplication(sys.argv)
window = uic.loadUi("mainwindow.ui")
window.show()
app.exec()