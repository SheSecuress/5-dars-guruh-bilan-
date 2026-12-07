import sys
from PyQt5.QtWidgets import QApplication, QWidget,QLabel, QLineEdit, QPushButton,QVBoxLayout

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Ro'yhatdan o'tish")
oyna.resize(400,200)
layout = QVBoxLayout()

name = QLineEdit(oyna)
name.setPlaceholderText("First name: ")
layout.addWidget(name)

name1= QLineEdit(oyna)
name1.setPlaceholderText("Last name:")
layout.addWidget(name1)

num = QLineEdit(oyna)
num.setPlaceholderText("Phone Number:")
layout.addWidget(num)

button = QPushButton("Add new contact",oyna)
button.move(10,150)
layout.addWidget(button)

label = QLabel("",oyna)
layout.addWidget(label)

oyna.setLayout(layout)

def show_name():
    ism = name.text()
    ism1 = name1.text()
    phone = num.text()
    label.setText(f"First name:{ism}\nLast name: {ism1}\nPhone number: {phone}")

button.clicked.connect(show_name)
oyna.show()
sys.exit(app.exec_())

