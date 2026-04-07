import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QHBoxLayout

class Mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1 = QPushButton("#1")
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")
        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_widget.setLayout(hbox)

        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")

        self.setStyleSheet(""" 
            QPushButton{
                font-size: 40px;
                font-family: Times New Roman;
                padding: 15px 75px;
                margin: 25px;
                border: 3px solid;
                border-radius: 15px;    
            }
            QPushButton#button1{
                background-color: rgb(70, 131, 171);
            }
            QPushButton#button2{
                background-color: red;
            }
            QPushButton#button3{
                background-color: #3fd166;
            }
            QPushButton#button1:hover{
                background-color: rgb(79, 121, 111);
            }
            QPushButton#button2:hover{
                background-color: orange;
            }
            QPushButton#button3:hover{
                background-color: #394382;
            }
        """)




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec_())
