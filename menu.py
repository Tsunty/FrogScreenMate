from PyQt5.QtWidgets import QMenu, QApplication

def contextMenu(self, event):
    menu = QMenu(self)
    menu.addAction("Сидеть" if self.isSettings.isJump else "Бегать", lambda: NOTsit(self))
    menu.addAction("НЕ СРАТЬ" if self.isSettings.isPoop else "СРАТЬ", lambda: NOTpoop(self))
    menu.addAction("вкл Фразы" if not self.isSettings.isPhrase else "выкл Фразы", lambda: NOTphrase(self))
    menu.addAction("вкл Звуки" if not self.isSettings.isSound else "выкл Звуки", lambda: NOTsound(self))
    menu.addAction("LGBT+" if not self.isSettings.isLGBT else "Натурал", lambda: NOTlgbt(self))
    menu.addAction("Выход", QApplication.quit)
    menu.exec_(event.globalPos())

def NOTsit(self):
    self.isSettings.isJump = not self.isSettings.isJump

def NOTpoop(self):
    self.isSettings.isPoop = not self.isSettings.isPoop

def NOTphrase(self):
    self.isSettings.isPhrase = not self.isSettings.isPhrase

def NOTsound(self):
    self.isSettings.isSound = not self.isSettings.isSound

def NOTlgbt(self):
    self.isSettings.isLGBT = not self.isSettings.isLGBT
    if not self.isSettings.isLGBT:
        self.hue_shift = 0
