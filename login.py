import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit,QPushButton, QMessageBox

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Login / parol")
oyna.resize(400, 200)

label = QLabel("", oyna)
label.move(30, 70)
label.resize(300,30)

login = QLineEdit(oyna)
login.move(10,10)
login.setPlaceholderText("Login: ")

parol = QLineEdit(oyna)
parol.move(10,40)
parol.setPlaceholderText("Parol:")

btn = QPushButton("Show Login", oyna)
btn.move(10,70)

def valid_login():
    amal = login.text()
    if len(amal) == 0:
        QMessageBox().warning(oyna, "Warning", "Login maydon bo'sh qolgan")
        return False
    return True

def valid_parol():
    prl = parol.text()
    if len(prl) == 0:
        QMessageBox().warning(oyna, "Warning", "Parol maydon bo'sh qolgan")
        return False
    return True

def check():
    if valid_login() and valid_parol():
        if parol.text() == "admin" and login.text() == "admin":
            QMessageBox().about(oyna, "Admin", "Xush kelibsiz!")
        else:
            QMessageBox().warning(oyna, "warning", f"Login va parol xato!")


btn.clicked.connect(check)
oyna.show()
sys.exit(app.exec_())