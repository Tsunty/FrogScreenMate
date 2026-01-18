import random

from RPS import handle_rps
from animations import idle, jump, croak, sit_hookah, smoke_hookah, rps_anim
from color_utils import get_pixmap
from config import PHRASES
from poop_window import PoopWindow
from sounds import play_sounds, poop_sound
from PyQt5.QtGui import QTransform
from speech_bubble import update_bubble_pos


def spawn_poop(self):
    if self.isSettings.isPoop:
        if self.isSettings.isSound:
            poop_sound.play()
        poop = PoopWindow(self.geometry())
        poop.show()
        self.poops.append(poop)

def random_phrase(self):
    if random.randint(0, 50) == 0 and self.isSettings.isPhrase:
        self.bubble.say(random.choice(PHRASES))

def random_state(self):
    # 1/10 шанс анимации
    if random.randint(0, 10) == 0:
        self.isHookah = False
        anims = [idle, croak]
        
        if self.isSettings.isJump:
            anims.append(jump)
        new_anim = random.choice(anims)
        
        if new_anim != self.anim:
            self.anim = new_anim
            self.frame = 0
            self.dir = random.choice([-1, 1])
    
    # 1/100 шанс сесть курить
    elif random.randint(0, 100) == 0 and not self.isHookah:
        self.anim = sit_hookah
        self.frame = 1
        self.isHookah = True

    elif random.randint(0, 50) == 0:
        spawn_poop(self)

def changeFrames(self):
    pix = get_pixmap(self, self.anim[self.frame])
    if self.dir == 1:
        pix = pix.transformed(QTransform().scale(-1, 1))
    self.hero.setPixmap(pix)
    self.frame = (self.frame + 1) % len(self.anim)

def animateFunc(self):
    play_sounds(self)
    update_bubble_pos(self)
    if not self.RPSconfigs.RPS_cooldown:
        if handle_rps(self):
            changeFrames(self)
            return
    
    # Если курит
    if self.frame == 0 and self.isHookah:
        self.anim = smoke_hookah

    #Анимация закончилась
    if self.frame == 0:
        random_phrase(self)
        random_state(self)
        

    if self.isSettings.isLGBT:
        self.hue_shift = random.randint(0, 359)
        self.sat_mul = random.randint(0,255)

    if self.anim == jump and self.frame >= 2:
        self.move_pet()

    changeFrames(self)
