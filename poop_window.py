from PyQt5.QtWidgets import QMainWindow, QLabel
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt, QTimer
from animations import poop

class PoopWindow(QMainWindow):
    def __init__(self, pos):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        # self.setAttribute(Qt.WA_TranslucentBackground)

        self.resize(64, 64)
        self.move(pos.x(), pos.y() + 56)

        self.label = QLabel(self)
        self.label.setPixmap(QPixmap(poop[0]))
        self.label.setGeometry(0, 0, 64, 64)

        self.frame = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(150)

    def animate(self):
        self.label.setPixmap(QPixmap(poop[self.frame]))
        self.frame = (self.frame + 1) % len(poop)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.close()
