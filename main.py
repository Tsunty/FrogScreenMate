import sys
import resources_rc
from PyQt5.QtWidgets import QApplication
from pet_window import PetWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)

    pet1 = PetWindow()
    pet2 = PetWindow(y=100)

    pet1.secondFrog = pet2
    pet1.show()
    
    pet2.secondFrog = pet1
    pet2.hue_shift = 180
    pet2.dir = -1
    pet2.show()

    sys.exit(app.exec_())
