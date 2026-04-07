# PyQt5 intro

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My GUI")
        self.setGeometry(500, 300, 700, 700)
        self.setWindowIcon(QIcon("ProfilePic.jpg"))

        label = QLabel("Hello", self)
        label.setFont(QFont("Times New Roman", 40))
        label.setGeometry(95, 10, 500, 100)
        label.setStyleSheet("color: #83b8cc;"
                            "background-color: grey;"
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline;")                 # you can do "color: blue;" or use HEX or RGB values from a color picker
        
        #label.setAlignment(Qt.AlignTop)     # VERICALLY TOP
        #label.setAlignment(Qt.AlignBottom)  # VERTIALLY BOTTOM
        #label.setAlignment(Qt.AlignVCenter)  # VERTICALLY CENTER 

        #label.setAlignment(Qt.AlignRight)   # HORIZONTALLY RIGHT
        #label.setAlignment(Qt.AlignHCenter)   # HORIZONTALLY CENTER

        #label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)   # CENTER & CENTER
        #label.setAlignment(Qt.AlignBottom | Qt.AlignLeft) #     LEFT & BOTTOM
        label.setAlignment(Qt.AlignCenter)      #Short cut for (CENTER & CENTER)


        #CREATING BACKGROUND
        background_label = QLabel(self)                            #1. make a label
        background_label.setGeometry(0, 0, 250, 250)

        pixmap = QPixmap('backgroundPic.jpg')                   #2. access image file
        background_label.setPixmap(pixmap)

        background_label.setScaledContents(True)        # image will now scale to the size of the label

        background_label.setGeometry((self.width() - background_label.width()) // 2,      # "//" is integer division; this just means it will divided and round to nearest whole number (you can NOT have half a pixel)
                                     (self.height() - background_label.height()) // 2, 
                                     background_label.width(), 
                                     background_label.height())

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()