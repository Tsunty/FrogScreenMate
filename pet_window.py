import random
from PyQt5.QtWidgets import QMainWindow, QLabel, QDesktopWidget
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt, QTimer

from animation import animateFunc
from animations import idle, wtf
from menu import contextMenu
from config import FROG_SIZE, ANIMATION_INTERVAL, MOVE_SPEED, PetSettings, RPSSettings
from speech_bubble import SpeechBubbleWindow

class PetWindow(QMainWindow):
    def __init__(self, y = 0):
        super().__init__()

        self.dragging = False
        self.poops = []
        self.secondFrog = None
        self.isHookah = False

        self.RPSconfigs = RPSSettings()
        self.isSettings = PetSettings()
        
        self.hue_shift = 0
        self.sat_mul = random.randint(0,255)
        self.pixmap_cache = {}

        desktop = QDesktopWidget().screenGeometry()
        self.sw, self.sh = desktop.width(), desktop.height()

        self.hero = QLabel(self)
        self.hero.setPixmap(QPixmap(idle[0]))
        self.hero.setGeometry(0, 0, FROG_SIZE, FROG_SIZE)
        self.bubble = SpeechBubbleWindow()

        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint| Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.resize(FROG_SIZE, FROG_SIZE)
        self.move(self.sw // 2 + y, self.sh // 2)

        self.anim = idle
        self.frame = 0
        self.dir = 1

        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self.animate)
        self.anim_timer.start(ANIMATION_INTERVAL)

    def animate(self):
        animateFunc(self)

    def move_pet(self):
        x, y = self.x(), self.y()
        if x <= 0 or x >= self.sw - FROG_SIZE:
            self.dir *= -1
        self.move(x + MOVE_SPEED * self.dir, y + random.randint(-20, 20))

    def contextMenuEvent(self, event):
        contextMenu(self, event)

    # Drag & Drop
    def mousePressEvent(self, e):
        self.anim = wtf
        self.frame = 0
        if e.button() == Qt.LeftButton:
            self.dragging = True
            self.offset = e.globalPos() - self.pos()

    def mouseMoveEvent(self, e):
        if self.dragging:
            self.move(e.globalPos() - self.offset)

    def mouseReleaseEvent(self, e):
        self.dragging = False
