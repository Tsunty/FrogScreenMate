from PyQt5.QtWidgets import QMainWindow, QLabel
from PyQt5.QtCore import QTimer, Qt

def update_bubble_pos(self):
    x = self.x() + self.width() // 2 - self.bubble.width() // 2
    y = self.y() - self.bubble.height()
    self.bubble.move_to(x, y)

class SpeechBubbleWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.label = QLabel(self)
        self.label.setStyleSheet("""
            color: white;
            font-size: 16px;
            background: rgba(0, 0, 0, 120);
            border-radius: 10px;
            padding: 8px;
        """)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.hide()

        self.type_timer = QTimer()
        self.type_timer.timeout.connect(self.update_text)

        # Таймер для скрытия после полного текста
        self.hide_timer = QTimer()
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self.hide)

        self.full_text = ""
        self.current_text = ""
        self.char_index = 0

    def say(self, text, speed=40):
        self.full_text = text
        self.current_text = ""
        self.char_index = 0

        self.label.setText("")
        self.label.adjustSize()
        self.resize(self.label.size())
        self.label.show()
        self.show()

        self.type_timer.start(speed)
        self.hide_timer.stop()  # отменяем предыдущий таймер

    def update_text(self):
        if self.char_index < len(self.full_text):
            self.current_text += self.full_text[self.char_index]
            self.label.setText(self.current_text)
            self.label.adjustSize()
            self.resize(self.label.size())
            self.char_index += 1
        else:
            self.type_timer.stop()
            # когда текст дописан — через 1 секунду скрываем
            self.hide_timer.start(2000)


    def move_to(self, x, y):
        self.move(x, y)

