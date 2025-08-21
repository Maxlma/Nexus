# >>> 2023 USP
# >>> Nexus Desktop V0.00.1
# >>> Escrito por Marcio Amorim
# >>> Projeto Doutorado 2023/2027
# >>> marciolma@gmail.com
# >>> Subscript: www.openlabbrasil.com.br


import serial
import threading
import numpy as np
import sys

from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QComboBox, QMessageBox, QWidget, QVBoxLayout, \
    QPushButton, QFileDialog
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QPalette, QColor
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from PyQt5.QtGui import QPixmap, QColor, QFont
from serial.tools import list_ports
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        ## SUB ROTINAS ##
        self.setupUi(self)
        self.refresh_serial_ports()

    def setupUi(self, MainWindow):
        ############ MAIN WINDOW FRAME ##################
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1920, 960)
        MainWindow.setMinimumSize(QtCore.QSize(1920, 960))
        MainWindow.setMaximumSize(QtCore.QSize(1920, 960))
        MainWindow.setStyleSheet("background-color: darkgray;")
        font = QtGui.QFont()
        font.setPointSize(12)
        MainWindow.setFont(font)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        ######################Image#######################
        image_label = QLabel()
        # Load and set the image using QPixmap
        image_path = "./img/nexus.png"  # Replace with the actual image file path
        pixmap = QPixmap(image_path)
        image_label.setPixmap(pixmap)

        ############## Matplog Widget #####################
        self.central_widget = QtWidgets.QWidget(self.centralwidget)
        self.central_widget.setGeometry(QtCore.QRect(400, 432, 1500, 530))
        self.central_widget.setMinimumSize(QtCore.QSize(1500, 530))
        self.central_widget.setMinimumSize(QtCore.QSize(1500, 530))
        self.widget = QVBoxLayout(self.central_widget)
        self.figure = Figure(figsize=(1, 1), dpi=150)
        self.canvas = FigureCanvas(self.figure)
        self.widget.addWidget(self.canvas)

        ############# RELOADT BTN ##########################
        self.pushButton_reload = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_reload.setGeometry(QtCore.QRect(400, 130, 100, 60))
        # self.pushButton_start.setMinimumSize(QtCore.QSize(370, 120))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(16)
        font.setBold(True)
        self.pushButton_reload.setStyleSheet("background-color: lightgray;")
        self.pushButton_reload.setFont(font)
        self.pushButton_reload.setObjectName("pushButton_refresh")

        ############# START BTN ##########################
        self.pushButton_start = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_start.setGeometry(QtCore.QRect(20, 440, 370, 160))
        # self.pushButton_start.setMinimumSize(QtCore.QSize(370, 120))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(20)
        font.setBold(True)
        self.pushButton_start.setStyleSheet("background-color: lightgray;")
        self.pushButton_start.setFont(font)
        self.pushButton_start.setObjectName("pushButton_start")

        ############# RECORD BTN ##########################
        self.pushButton_record = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_record.setGeometry(QtCore.QRect(20, 610, 370, 160))
        # self.pushButton_record.setMinimumSize(QtCore.QSize(370, 120))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(20)
        font.setBold(True)
        self.pushButton_record.setStyleSheet("background-color: lightgray;")
        self.pushButton_record.setFont(font)
        self.pushButton_record.setObjectName("pushButton_record")

        ############# LOAD BTN ##########################
        self.pushButton_load = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_load.setGeometry(QtCore.QRect(20, 780, 370, 160))
        # self.pushButton_load.setMinimumSize(QtCore.QSize(370, 120))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(20)
        font.setBold(True)
        self.pushButton_load.setFont(font)
        self.pushButton_load.setStyleSheet("background-color: lightgray;")
        self.pushButton_load.setObjectName("pushButton_load")

        ##################COMBOBOX#######################
        self.combo_box = QComboBox()
        self.comboBox_source = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox_source.setGeometry(QtCore.QRect(20, 120, 370, 80))
        # self.comboBox_source.setMinimumSize(QtCore.QSize(200, 100))
        # self.comboBox_source.setMaximumSize(QtCore.QSize(200, 100))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(20)
        font.setBold(True)
        self.comboBox_source.setStyleSheet("background-color: white;")
        self.comboBox_source.setFont(font)
        self.comboBox_source.setObjectName("comboBox_source")

        self.comboBox_channel = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox_channel.setGeometry(QtCore.QRect(20, 300, 370, 80))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(20)
        font.setBold(True)
        self.comboBox_channel.setStyleSheet("background-color: white;")
        self.comboBox_channel.setFont(font)
        self.comboBox_channel.setObjectName("comboBox_channel")

        ################### RADIO BTN ##########################
        self.radioButton = QtWidgets.QRadioButton(self.centralwidget)
        self.radioButton.setGeometry(QtCore.QRect(1100, 50, 161, 61))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(14)
        font.setBold(True)
        self.radioButton.setFont(font)
        self.radioButton.setObjectName("radioButton")
        self.radioButton_2 = QtWidgets.QRadioButton(self.centralwidget)
        self.radioButton_2.setGeometry(QtCore.QRect(1100, 120, 161, 61))
        self.radioButton_2.setObjectName("radioButton_2")
        self.radioButton_3 = QtWidgets.QRadioButton(self.centralwidget)
        self.radioButton_3.setGeometry(QtCore.QRect(1100, 200, 161, 61))
        self.radioButton_3.setObjectName("radioButton_3")

        ###################CONECTA BOTOES ###########################
        self.pushButton_reload.clicked.connect(self.refresh_serial_ports)
        self.pushButton_start.clicked.connect(self.toggle_serial_plot)
        self.pushButton_record.clicked.connect(self.record_serial_data)
        self.pushButton_load.clicked.connect(self.load_and_plot_data)

        #################  Initialize variables for serial data and plot ################
        self.data = []
        self.serial_thread = None
        self.plot_thread = None
        self.is_plotting = False

        #################### LABELS (TEXTO PROGRAMA) ##############################

        self.label_source = QtWidgets.QLabel(self.centralwidget)
        self.label_source.setGeometry(QtCore.QRect(100, 70, 250, 50))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(18)
        font.setBold(True)
        font.setWeight(75)
        self.label_source.setFont(font)
        self.label_source.setObjectName("label_source")
        self.channels_source = QtWidgets.QLabel(self.centralwidget)
        self.channels_source.setGeometry(QtCore.QRect(90, 250, 250, 50))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(18)
        font.setBold(True)
        font.setWeight(75)
        self.channels_source.setFont(font)
        self.channels_source.setObjectName("channels_source")
        self.freq_label = QtWidgets.QLabel(self.centralwidget)
        self.freq_label.setGeometry(QtCore.QRect(940, 60, 141, 51))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(15)
        font.setBold(True)
        font.setWeight(75)
        self.freq_label.setFont(font)
        self.freq_label.setObjectName("freq_label")

        ###################### LOAD MAIN  WINDOW ########################
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1920, 27))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        ####### ROTINAS EXTRAS #######
        self.refresh_serial_ports()

    def refresh_serial_ports(self):
        # Clear the ComboBox and populate it with available serial ports
        self.comboBox_source.clear()
        self.comboBox_channel.clear()
        ports = serial.tools.list_ports.comports()
        for port in ports:
            self.comboBox_source.addItem(port.device)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.pushButton_start.setText(_translate("MainWindow", "START"))
        self.pushButton_reload.setText(_translate("MainWindow", "RELOAD"))
        self.pushButton_record.setText(_translate("MainWindow", "RECORD"))
        self.pushButton_load.setText(_translate("MainWindow", "LOAD"))
        self.label_source.setText(_translate("MainWindow", "INPUT SELECT"))
        self.channels_source.setText(_translate("MainWindow", "CHANNEL SELECT"))
        self.freq_label.setText(_translate("MainWindow", "TOOLS SELECT"))

    def toggle_serial_plot(self):
        # Function to start/stop serial communication and plot data

        if self.is_plotting:
            # Stop plotting
            self.is_plotting = False
            self.pushButton_start.setText("START")
            if self.serial_thread and self.serial_thread.is_alive():
                self.serial_thread.join()
            if self.plot_thread and self.plot_thread.is_alive():
                self.plot_thread.join()
        else:
            # Start plotting
            self.is_plotting = True
            self.pushButton_start.setText("STOP")
            self.data.clear()
            self.serial_thread = threading.Thread(target=self.read_serial)
            self.serial_thread.daemon = True
            self.serial_thread.start()
            self.plot_thread = threading.Thread(target=self.update_plot)
            self.plot_thread.daemon = True
            self.plot_thread.start()

    def read_serial(self):
        # Function to read serial data
        selected_port = self.comboBox_source.currentText()
        with serial.Serial(selected_port, baudrate=115200) as port:  # "/dev/ttyUSB1"
            while self.is_plotting:
                try:
                    line = port.readline().decode().strip()
                    value = float(line)
                    self.data.append(value)
                    if len(self.data) > 100:
                        self.data.pop(0)
                except (ValueError, serial.SerialException):
                    pass

    def update_plot(self):
        # Function to update the Matplotlib plot

        while self.is_plotting:
            self.figure.clear()
            ax = self.figure.add_subplot(111)
            ax.plot(np.arange(len(self.data)), self.data)
            ax.set_title("Nome do Grafico\n Segunda Linha")
            ax.set_xlabel("TIME IN SEC")
            ax.set_ylabel("BITS")
            self.canvas.draw()

    def record_serial_data(self):
        # Function to record and save serial data to a file
        filename, _ = QFileDialog.getSaveFileName(self, "Save Data", "", "Text Files (*.txt);;All Files (*)")
        if filename:
            with open(filename, "w") as file:
                for value in self.data:
                    file.write(str(value) + "\n")

    def load_and_plot_data(self):
        # Function to load and plot previously recorded data
        filename, _ = QFileDialog.getOpenFileName(self, "Load Data", "", "Text Files (*.txt);;All Files (*)")
        if filename:
            self.data.clear()
            with open(filename, "r") as file:
                for line in file:
                    try:
                        value = float(line.strip())
                        self.data.append(value)
                    except ValueError:
                        pass
            self.figure.clear()
            ax = self.figure.add_subplot(111)
            ax.plot(np.arange(len(self.data)), self.data)
            self.canvas.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
