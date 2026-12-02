import sys

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow
import math as m
from ui import Ui_MainWindow

from PyQt6.QtGui import QPixmap, QPainter, QColor
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QInputDialog, QPushButton, QLineEdit
import random


class DrawCircle(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.base = [30, 50, 40, 20]
        self.pushButton.clicked.connect(self.obrab)

    def obrab(self):
        self.paint = True
        self.update()

    def paintEvent(self, event):
        try:
            if self.paint == True:
                qp: QPainter = QPainter()
                qp.begin(self)
                x = self.base[0]
                y = self.base[1]
                r = random.randint(0, 100)
                qp.setBrush(QColor(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
                qp.drawEllipse(x, y, r, r)
                qp.end()
        except Exception:
            pass


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = DrawCircle()
    ex.show()
    sys.exit(app.exec())
