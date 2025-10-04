try:
    from PySide2 import QtCore, QtGui, QtWidgets
    from shiboken2 import wrapInstance
except:
    from PySide6 import QtCore, QtGui, QtWidgets
    from shiboken6 import wrapInstance

import maya.OpenMayaUI as omui

ROOT_RESOURCE_DIR = 'C:/Users/thamm/OneDrive/Documents/maya/2024/scripts/myStyleTool/resources'

class MyStyleToolDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('My Tool')
        self.resize(360,360)

        self.mainLayout = QtWidgets.QVBoxLayout()
        self.setLayout(self.mainLayout)
        self.setStyleSheet('background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4f82c4, stop:1 #2D3250);')

        self.imageLabel = QtWidgets.QLabel()
        self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/images/smile.png")
        scaled_pixmap = self.imagePixmap.scaled(
            QtCore.QSize(324,324),
            QtCore.Qt.KeepAspectRatio,
            QtCore.Qt.SmoothTransformation
        )
        self.imageLabel.setPixmap(scaled_pixmap)
        self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.mainLayout.addWidget(self.imageLabel)

        self.nameLayout = QtWidgets.QHBoxLayout()
        self.mainLayout.addLayout(self.nameLayout)
        self.nameLabel = QtWidgets.QLabel('Name :')
        self.nameLineEdit = QtWidgets.QLineEdit()
        self.nameLayout.addWidget(self.nameLabel)
        self.nameLayout.addWidget(self.nameLineEdit)

        self.buttonLayout = QtWidgets.QHBoxLayout()
        self.mainLayout.addLayout(self.buttonLayout)

        self.createButton = QtWidgets.QPushButton('Create')
        self.createButton.setStyleSheet(
            """
                QPushButton {
                    background-color: #F6B17A;
                    color: white;
                    border-radius: 10px;
                    font-size: 20px;
                    padding: 8px;
                    font-family: Comfortaa;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 red, stop:1 blue);
                }
                QPushButton:pressed {
                    background-color: navy;
                }
            """
        )

        self.buttonLayout.addWidget(self.createButton)


def run():
    global ui
    try:
        ui.close()
    except:
        pass

    ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
    ui = MyStyleToolDialog(parent=ptr)
    ui.show()
