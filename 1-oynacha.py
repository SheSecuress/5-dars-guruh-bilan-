import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Mening loyiham")
oyna.resize(400, 200)

label = QLabel("O'zim haqimda", oyna)
label.move(150, 100)

oyna.show()
sys.exit(app.exec_())