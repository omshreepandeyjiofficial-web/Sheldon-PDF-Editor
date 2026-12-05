import sys
from PyQt6.QtWidgets import QApplication, QMainWindow

class SheldonPDFEditor(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sheldon PDF Editor")
        self.resize(1200, 800)

app = QApplication(sys.argv)

window = SheldonPDFEditor()
window.show()

sys.exit(app.exec())
