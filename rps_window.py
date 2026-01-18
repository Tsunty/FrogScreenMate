from PyQt5.QtWidgets import QMainWindow, QLabel
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap, QTransform

class RPSImageWindow(QMainWindow):
    def __init__(self, parent, choice):
        super().__init__()
        self.parent_pet = parent
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        self.choiceRPS = choice

        self.resize(64, 64)
        pos = parent.geometry()
        self.move(pos.x(), pos.y())

        self.label = QLabel(self)
        self.label.setPixmap(QPixmap(choice[0]))
        self.label.setGeometry(0, 0, 64, 64)
        
        self.frame = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(150)

        self.update_pos()
        self.show()


    def animate(self):
        pix = QPixmap(self.choiceRPS[self.frame])
        if self.parent_pet.dir == -1:
            pix = pix.transformed(QTransform().scale(-1, 1))
        self.label.setPixmap(pix)

        self.update_pos()
        self.frame = (self.frame + 1) % len(self.choiceRPS)

    def update_pos(self):
        """Позиция над лягушкой"""
        geo = self.parent_pet.geometry()
        x = geo.x() + geo.width() // 2 - self.width() // 2
        y = geo.y() - self.height() + 50
        self.move(x, y)
