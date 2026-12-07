import sys
from PyQt5.QtWidgets import QApplication, QWidget,QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Ro'yhatdan o'tish")
oyna.resize(400,200)

label = QLabel("",oyna)
label.move(30,70)
label.resize(300,150)

name = QLineEdit(oyna)
name.move(10,20)
name.resize(150,40)
name.setPlaceholderText("First name: ")

name1= QLineEdit(oyna)
name1.move(10,60)
name1.resize(150,40)
name1.setPlaceholderText("Last name:")

num = QLineEdit(oyna)
num.move(10,100)
num.resize(150,40)
num.setPlaceholderText("Phone Number:")


btn = QPushButton("Add new contact",oyna)
btn.move(10,150)

oyna.show()
sys.exit(app.exec_())

