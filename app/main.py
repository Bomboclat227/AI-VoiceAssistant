from PyQt5.QtWidgets import QApplication
from gui import AssistantGUI
import sys

app = QApplication(sys.argv)
window = AssistantGUI()
window.show()
sys.exit(app.exec_())
