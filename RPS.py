import random
from PyQt5.QtCore import QTimer
from animations import rps_anim, rps_scissors, rps_rock, rps_paper, jump
from rps_window import RPSImageWindow

RPS = [rps_scissors, rps_rock, rps_paper]

def handle_rps(self):
    if not self.secondFrog:
        return False

    if self.RPSconfigs.isPlayingRPS or self.secondFrog.RPSconfigs.isPlayingRPS:
        return True

    if is_near(self, self.secondFrog):
        face_each_other(self, self.secondFrog)
        start_rps(self)
        start_rps(self.secondFrog)
        rps_round(self)
        return True
    
    return False


def start_rps(self):
    self.RPSconfigs.isPlayingRPS = True
    self.anim = rps_anim
    self.frame = 0


def rps_round(self):
    self.RPSconfigs.RPS_choice = random.choice(RPS)
    self.secondFrog.RPSconfigs.RPS_choice = random.choice(RPS)
    
    result = get_result(self.RPSconfigs.RPS_choice, self.secondFrog.RPSconfigs.RPS_choice)
    if result == 1:
        self.RPSconfigs.RPS_wins += 1
    elif result == -1:
        self.secondFrog.RPSconfigs.RPS_wins += 1

    RPSbubble(self)
    RPSbubble(self.secondFrog)

    if self.RPSconfigs.RPS_wins == 3:
        finish_rps(self)
        return
    elif self.secondFrog.RPSconfigs.RPS_wins == 3:
        finish_rps(self.secondFrog)
        return

    QTimer.singleShot(1500, lambda: rps_round(self))

def RPSbubble(self):
    self.bubbleRPS = RPSImageWindow(self, self.RPSconfigs.RPS_choice)
    self.bubbleRPS.show()
    QTimer.singleShot(1000, lambda: self.bubbleRPS.close())

def get_result(a, b):
    a = a[0]
    b = b[0]
    if a == b:
        return 0
    wins = {
        rps_rock[0]: rps_scissors[0],
        rps_scissors[0]: rps_paper[0],
        rps_paper[0]: rps_rock[0]
    }
    return 1 if wins[a] == b else -1

def finish_rps(self):
    self.bubble.say("Я выиграл 😎")
    end_rps(self)
    end_rps(self.secondFrog)

def end_rps(self):
    self.RPSconfigs.RPS_cooldown = True
    self.anim = jump
    self.RPSconfigs.RPS_wins = 0
    self.frame = 0
    self.RPSconfigs.isPlayingRPS = False
    self.RPSconfigs.RPS_choice = None
    self.dir = -self.dir
    QTimer.singleShot(5000, lambda: setattr(self.RPSconfigs, 'RPS_cooldown', False))



def is_near(self, other, dist=100):
        if not other:
            return False
        dx = abs(self.x() - other.x())
        dy = abs(self.y() - other.y())
        return dx < dist and dy < dist


def face_each_other(a, b):
    if a.x() < b.x():
        a.dir = 1
        b.dir = -1
    else:
        a.dir = -1
        b.dir = 1
