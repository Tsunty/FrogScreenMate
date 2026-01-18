from PyQt5.QtMultimedia import QSound
from animations import croak, smoke_hookah

croak_sound = QSound(":/asset/sounds/croak.wav")
smoking_sound = QSound(":/asset/sounds/smoking.wav")
poop_sound = QSound(":/asset/sounds/poop.wav")

def play_sounds(self):
    if self.isSettings.isSound:
        if self.anim == croak and self.frame in (3, 6):
            croak_sound.play()

        if self.anim == smoke_hookah and self.frame == 0:
                smoking_sound.play()