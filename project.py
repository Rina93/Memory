from PyQt5 import QtCore, QtGui, QtWidgets, QtTest
from datetime import datetime
import random
import rating
from functools import partial 


"""Класс карточки"""
class Card:
    def __init__(self, color):
        self.color = color # цвет
        self.opened = False # открыта ли карточка
        self.pair = None # ссылка на пару

# рейтинг
rating_score_all = rating.read()

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 500)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setStyleSheet("")
        self.centralwidget.setObjectName("centralwidget")
        self.tabWidget = QtWidgets.QTabWidget(self.centralwidget)
        self.tabWidget.setGeometry(QtCore.QRect(0, 0, 800, 500))
        self.tabWidget.setObjectName("tabWidget")
        self.easy = QtWidgets.QWidget()
        self.easy.setObjectName("easy")
        self.answer_button = QtWidgets.QPushButton(self.easy)
        self.answer_button.setGeometry(QtCore.QRect(580, 380, 170, 60))

        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(13)
        self.answer_button.setFont(font)
        self.answer_button.setStyleSheet("background-color: rgb(218, 218, 218);")
        self.answer_button.setObjectName("answer_button")
        self.answer_button.clicked.connect(self.check_color)

        self.answer_start = QtWidgets.QPushButton(self.easy)
        self.answer_start.setGeometry(QtCore.QRect(530, 380, 60, 60))
        self.answer_start.setFont(font)
        self.answer_start.setStyleSheet("background-color: rgb(218, 218, 218);")
        self.answer_start.setObjectName("answer_button")
        self.answer_start.clicked.connect(self.start_1)
        self.answer_button.setEnabled(False)

        self.words_bot = QtWidgets.QLabel(self.easy)
        self.words_bot.setGeometry(QtCore.QRect(20, 20, 761, 111))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(14)
        self.words_bot.setFont(font)
        self.words_bot.setStyleSheet("background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
"border-color: rgb(99, 200, 161);\n"
"")
        self.words_bot.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.words_bot.setObjectName("words_bot")
        self.time_1 = QtWidgets.QLabel(self.easy)
        self.time_1.setGeometry(QtCore.QRect(100, 80, 201, 31))
        self.time_1.setFont(font)
        self.time_1.setObjectName("time_1")

        self.rating1 = QtWidgets.QLabel(self.easy)
        self.rating1.setGeometry(QtCore.QRect(480, 80, 201, 31))
        self.rating1.setFont(font)
        self.rating1.setObjectName("rating1")

        self.color = QtWidgets.QPlainTextEdit(self.easy)
        self.color.setGeometry(QtCore.QRect(60, 170, 180, 150))
        self.color.setReadOnly(True)
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(14)
        self.color.setFont(font)
        self.color.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.color.setObjectName("color")
        self.comboBox_1 = QtWidgets.QComboBox(self.easy)
        self.comboBox_1.setGeometry(QtCore.QRect(350, 170, 125, 35))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.comboBox_1.setFont(font)
        self.comboBox_1.setObjectName("comboBox_1")
        self.comboBox_1.addItem("")
        self.comboBox_1.addItem("")
        self.comboBox_1.addItem("")
        self.comboBox_1.addItem("")
        self.comboBox_1.addItem("")
        self.comboBox_1.addItem("")
        self.number_1 = QtWidgets.QLabel(self.easy)
        self.number_1.setGeometry(QtCore.QRect(320, 175, 20, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.number_1.setFont(font)
        self.number_1.setObjectName("number_1")
        self.label_10 = QtWidgets.QLabel(self.easy)
        self.label_10.setGeometry(QtCore.QRect(40, 390, 220, 31))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(15)
        self.label_10.setFont(font)
        self.label_10.setObjectName("label_10")
        self.time_slider = QtWidgets.QSlider(self.easy)
        self.time_slider.setGeometry(QtCore.QRect(280, 390, 191, 41))
        self.time_slider.setOrientation(QtCore.Qt.Horizontal)
        self.time_slider.setObjectName("time_slider")
        self.comboBox_2 = QtWidgets.QComboBox(self.easy)
        self.comboBox_2.setGeometry(QtCore.QRect(350, 235, 125, 35))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.comboBox_2.setFont(font)
        self.comboBox_2.setObjectName("comboBox_2")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.number_2 = QtWidgets.QLabel(self.easy)
        self.number_2.setGeometry(QtCore.QRect(320, 240, 20, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.number_2.setFont(font)
        self.number_2.setObjectName("number_2")
        self.comboBox_3 = QtWidgets.QComboBox(self.easy)
        self.comboBox_3.setGeometry(QtCore.QRect(350, 295, 125, 35))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.comboBox_3.setFont(font)
        self.comboBox_3.setObjectName("comboBox_3")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.number_3 = QtWidgets.QLabel(self.easy)
        self.number_3.setGeometry(QtCore.QRect(320, 300, 20, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.number_3.setFont(font)
        self.number_3.setObjectName("number_3")
        self.number_4 = QtWidgets.QLabel(self.easy)
        self.number_4.setGeometry(QtCore.QRect(540, 175, 20, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.number_4.setFont(font)
        self.number_4.setObjectName("number_4")
        self.comboBox_4 = QtWidgets.QComboBox(self.easy)
        self.comboBox_4.setGeometry(QtCore.QRect(570, 170, 125, 35))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.comboBox_4.setFont(font)
        self.comboBox_4.setObjectName("comboBox_4")
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_5 = QtWidgets.QComboBox(self.easy)
        self.comboBox_5.setGeometry(QtCore.QRect(570, 235, 125, 35))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.comboBox_5.setFont(font)
        self.comboBox_5.setObjectName("comboBox_5")
        self.comboBox_5.addItem("")
        self.comboBox_5.addItem("")
        self.comboBox_5.addItem("")
        self.comboBox_5.addItem("")
        self.comboBox_5.addItem("")
        self.comboBox_5.addItem("")
        self.number_5 = QtWidgets.QLabel(self.easy)
        self.number_5.setGeometry(QtCore.QRect(540, 240, 20, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.number_5.setFont(font)
        self.number_5.setObjectName("number_5")
        self.comboBox_6 = QtWidgets.QComboBox(self.easy)
        self.comboBox_6.setGeometry(QtCore.QRect(570, 295, 125, 35))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.comboBox_6.setFont(font)
        self.comboBox_6.setObjectName("comboBox_6")
        self.comboBox_6.addItem("")
        self.comboBox_6.addItem("")
        self.comboBox_6.addItem("")
        self.comboBox_6.addItem("")
        self.comboBox_6.addItem("")
        self.comboBox_6.addItem("")
        self.number_6 = QtWidgets.QLabel(self.easy)
        self.number_6.setGeometry(QtCore.QRect(540, 300, 20, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.number_6.setFont(font)
        self.number_6.setObjectName("number_6")
        self.tabWidget.addTab(self.easy, "")
        self.average = QtWidgets.QWidget()
        self.average.setObjectName("average")
        self.words_bot_2 = QtWidgets.QLabel(self.average)
        self.words_bot_2.setGeometry(QtCore.QRect(20, 20, 751, 91))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(14)
        self.words_bot_2.setFont(font)
        self.words_bot_2.setStyleSheet("background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
"border-color: rgb(99, 200, 161);\n"
"")
        self.words_bot_2.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.words_bot_2.setObjectName("words_bot_2")
        self.words_user_2 = QtWidgets.QPlainTextEdit(self.average)
        self.words_user_2.setGeometry(QtCore.QRect(30, 300, 521, 121))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(14)
        self.words_user_2.setFont(font)
        self.words_user_2.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.words_user_2.setObjectName("words_user_2")

        self.answer_start2 = QtWidgets.QPushButton(self.average)
        self.answer_start2.setGeometry(QtCore.QRect(65, 165, 60, 60))
        self.answer_start2.setFont(font)
        self.answer_start2.setStyleSheet("background-color: rgb(218, 218, 218);")
        self.answer_start2.setObjectName("answer_button2")
        self.answer_start2.clicked.connect(self.func_math)
        self.answer_button.setEnabled(False)

        self.answer_button_2 = QtWidgets.QPushButton(self.average)
        self.answer_button_2.setGeometry(QtCore.QRect(590, 360, 170, 60))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(13)
        self.answer_button_2.setFont(font)
        self.answer_button_2.setStyleSheet("background-color: rgb(218, 218, 218);")
        self.answer_button_2.setObjectName("answer_button_2")
        self.answer_button_2.clicked.connect(self.answer_task)

        self.task = QtWidgets.QLabel(self.average)
        self.task.setGeometry(QtCore.QRect(170, 150, 231, 91))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(20)
        self.task.setFont(font)
        self.task.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.task.setStyleSheet("background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
"border-color: rgb(99, 200, 161);\n"
"")
        self.task.setAlignment(QtCore.Qt.AlignCenter)
        self.task.setObjectName("task")

        self.rating2 = QtWidgets.QLabel(self.average)
        self.rating2.setGeometry(QtCore.QRect(330, 60, 400, 31))
        font.setPointSize(15)
        self.rating2.setFont(font)
        self.rating2.setObjectName("rating2")

        self.answer_us = QtWidgets.QLabel(self.average)
        self.answer_us.setGeometry(QtCore.QRect(100, 340, 201, 31))
        self.answer_us.setFont(font)
        self.answer_us.setObjectName("answer_us")

        self.answer_user = QtWidgets.QPlainTextEdit(self.average)
        self.answer_user.setGeometry(QtCore.QRect(195, 340, 201, 31))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(10)
        self.answer_user.setFont(font)
        self.answer_user.setObjectName("answer_user")

        self.horizontalSlider = QtWidgets.QSlider(self.average)
        self.horizontalSlider.setGeometry(QtCore.QRect(540, 190, 181, 31))
        self.horizontalSlider.setOrientation(QtCore.Qt.Horizontal)
        self.horizontalSlider.setObjectName("horizontalSlider")
        self.label = QtWidgets.QLabel(self.average)
        self.label.setGeometry(QtCore.QRect(520, 150, 221, 31))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(15)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.average)
        self.label_2.setGeometry(QtCore.QRect(550, 225, 251, 31))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(12)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.time_2 = QtWidgets.QLabel(self.average)
        self.time_2.setGeometry(QtCore.QRect(80, 60, 201, 31))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(15)
        self.time_2.setFont(font)
        self.time_2.setObjectName("time_2")
        self.tabWidget.addTab(self.average, "")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")
        self.words_bot_3 = QtWidgets.QLabel(self.tab)
        self.words_bot_3.setGeometry(QtCore.QRect(30, 20, 730, 60))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(14)
        self.words_bot_3.setFont(font)
        self.words_bot_3.setStyleSheet("background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
"border-color: rgb(99, 200, 161);\n"
"")
        self.words_bot_3.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.words_bot_3.setObjectName("words_bot_3")

        self.horizontalSlider_2 = QtWidgets.QSlider(self.tab)
        self.horizontalSlider_2.setGeometry(QtCore.QRect(115, 410, 160, 21))
        self.horizontalSlider_2.setOrientation(QtCore.Qt.Horizontal)
        self.horizontalSlider_2.setObjectName("horizontalSlider_2")
        self.label_3 = QtWidgets.QLabel(self.tab)
        self.label_3.setGeometry(QtCore.QRect(105, 375, 201, 21))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(15)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")

        self.photo_1 = QtWidgets.QPushButton(self.tab)
        self.photo_1.setGeometry(QtCore.QRect(30, 110, 100, 100))
        self.photo_1.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_2 = QtWidgets.QPushButton(self.tab)
        self.photo_2.setGeometry(QtCore.QRect(160, 110, 100, 100))
        self.photo_2.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_3 = QtWidgets.QPushButton(self.tab)
        self.photo_3.setGeometry(QtCore.QRect(285, 110, 100, 100))
        self.photo_3.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_4 = QtWidgets.QPushButton(self.tab)
        self.photo_4.setGeometry(QtCore.QRect(410, 110, 100, 100))
        self.photo_4.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_5 = QtWidgets.QPushButton(self.tab)
        self.photo_5.setGeometry(QtCore.QRect(540, 110, 100, 100))
        self.photo_5.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_6 = QtWidgets.QPushButton(self.tab)
        self.photo_6.setGeometry(QtCore.QRect(660, 110, 100, 100))
        self.photo_6.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_7 = QtWidgets.QPushButton(self.tab)
        self.photo_7.setGeometry(QtCore.QRect(30, 240, 100, 100))
        self.photo_7.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_8 = QtWidgets.QPushButton(self.tab)
        self.photo_8.setGeometry(QtCore.QRect(160, 240, 100, 100))
        self.photo_8.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_9 = QtWidgets.QPushButton(self.tab)
        self.photo_9.setGeometry(QtCore.QRect(285, 240, 100, 100))
        self.photo_9.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_10 = QtWidgets.QPushButton(self.tab)
        self.photo_10.setGeometry(QtCore.QRect(410, 240, 100, 100))
        self.photo_10.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_11 = QtWidgets.QPushButton(self.tab)
        self.photo_11.setGeometry(QtCore.QRect(540, 240, 100, 100))
        self.photo_11.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.photo_12 = QtWidgets.QPushButton(self.tab)
        self.photo_12.setGeometry(QtCore.QRect(660, 240, 100, 100))
        self.photo_12.setStyleSheet(
            "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        
        self.card_in_game = False # игра с карточками в процессе
        self.card_game_state = [] # состояние карточек
        self.chosen_card = None # текущая выбранная карточка 

        # клик на карточки привязывается к функции click_photo. Функция partial добавляет в click_photo параметр i, которые значит текущий индекс
        for i in range(12):
            getattr(self, 'photo_' + str(i + 1)).clicked.connect(partial(self.click_photo, i))

        self.time_3 = QtWidgets.QLabel(self.tab)
        self.time_3.setGeometry(QtCore.QRect(530, 38, 300, 25))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(14)
        self.time_3.setFont(font)
        self.time_3.setObjectName("time_3")
        self.tabWidget.addTab(self.tab, "")

        self.background = QtWidgets.QLabel(self.centralwidget)
        self.background.setGeometry(QtCore.QRect(10, 10, 800, 500))
        self.background.setText("")
        self.background.setPixmap(QtGui.QPixmap("background.jpg"))
        self.background.setObjectName("background")
        self.background.raise_()
        self.tabWidget.raise_()
        MainWindow.setCentralWidget(self.centralwidget)

        self.answer_start3 = QtWidgets.QPushButton(self.tab)
        self.answer_start3.setGeometry(QtCore.QRect(330, 390, 60, 60))
        self.answer_start3.setFont(font)
        self.answer_start3.setStyleSheet("background-color: rgb(218, 218, 218);")
        self.answer_start3.setObjectName("answer_start3")
        self.answer_start3.clicked.connect(self.start_card_game)

        self.label_7 = QtWidgets.QLabel(self.tab)  # промежуток времени от 20 до 60 секунд
        self.label_7.setGeometry(QtCore.QRect(105, 435, 251, 31))
        font = QtGui.QFont()
        font.setFamily("Comic Sans MS")
        font.setPointSize(12)
        self.label_7.setFont(font)
        self.label_7.setObjectName("label_2")

        self.retranslateUi(MainWindow)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Memory"))
        self.answer_button.setText(_translate("MainWindow", "отправить"))
        self.answer_start.setText(_translate("MainWindow", ">"))
        self.answer_start2.setText(_translate("MainWindow", ">"))
        self.answer_start3.setText(_translate("MainWindow", ">"))
        self.words_bot.setText(_translate("MainWindow", "  Перед вами сейчас будут появляться разные цвета, ваша цель\n"
                                                        "  запомнить их в определенном порядке и воспроизвести его."))
        self.comboBox_1.setItemText(0, _translate("MainWindow", "Фиолетовый"))
        self.comboBox_1.setItemText(1, _translate("MainWindow", "Синий"))
        self.comboBox_1.setItemText(2, _translate("MainWindow", "Чёрный"))
        self.comboBox_1.setItemText(3, _translate("MainWindow", "Красный"))
        self.comboBox_1.setItemText(4, _translate("MainWindow", "Зелёный"))
        self.comboBox_1.setItemText(5, _translate("MainWindow", "Оранжевый"))
        self.number_1.setText(_translate("MainWindow", "1"))
        self.label_10.setText(_translate("MainWindow", "Время демонстрации:"))
        self.comboBox_2.setItemText(0, _translate("MainWindow", "Фиолетовый"))
        self.comboBox_2.setItemText(1, _translate("MainWindow", "Синий"))
        self.comboBox_2.setItemText(2, _translate("MainWindow", "Чёрный"))
        self.comboBox_2.setItemText(3, _translate("MainWindow", "Красный"))
        self.comboBox_2.setItemText(4, _translate("MainWindow", "Зелёный"))
        self.comboBox_2.setItemText(5, _translate("MainWindow", "Оранжевый"))
        self.number_2.setText(_translate("MainWindow", "2"))
        self.comboBox_3.setItemText(0, _translate("MainWindow", "Фиолетовый"))
        self.comboBox_3.setItemText(1, _translate("MainWindow", "Синий"))
        self.comboBox_3.setItemText(2, _translate("MainWindow", "Чёрный"))
        self.comboBox_3.setItemText(3, _translate("MainWindow", "Красный"))
        self.comboBox_3.setItemText(4, _translate("MainWindow", "Зелёный"))
        self.comboBox_3.setItemText(5, _translate("MainWindow", "Оранжевый"))
        self.number_3.setText(_translate("MainWindow", "3"))
        self.number_4.setText(_translate("MainWindow", "4"))
        self.comboBox_4.setItemText(0, _translate("MainWindow", "Фиолетовый"))
        self.comboBox_4.setItemText(1, _translate("MainWindow", "Синий"))
        self.comboBox_4.setItemText(2, _translate("MainWindow", "Чёрный"))
        self.comboBox_4.setItemText(3, _translate("MainWindow", "Красный"))
        self.comboBox_4.setItemText(4, _translate("MainWindow", "Зелёный"))
        self.comboBox_4.setItemText(5, _translate("MainWindow", "Оранжевый"))
        self.comboBox_5.setItemText(0, _translate("MainWindow", "Фиолетовый"))
        self.comboBox_5.setItemText(1, _translate("MainWindow", "Синий"))
        self.comboBox_5.setItemText(2, _translate("MainWindow", "Чёрный"))
        self.comboBox_5.setItemText(3, _translate("MainWindow", "Красный"))
        self.comboBox_5.setItemText(4, _translate("MainWindow", "Зелёный"))
        self.comboBox_5.setItemText(5, _translate("MainWindow", "Оранжевый"))
        self.number_5.setText(_translate("MainWindow", "5"))
        self.comboBox_6.setItemText(0, _translate("MainWindow", "Фиолетовый"))
        self.comboBox_6.setItemText(1, _translate("MainWindow", "Синий"))
        self.comboBox_6.setItemText(2, _translate("MainWindow", "Чёрный"))
        self.comboBox_6.setItemText(3, _translate("MainWindow", "Красный"))
        self.comboBox_6.setItemText(4, _translate("MainWindow", "Зелёный"))
        self.comboBox_6.setItemText(5, _translate("MainWindow", "Оранжевый"))
        self.number_6.setText(_translate("MainWindow", "6"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.easy), _translate("MainWindow", "easy"))
        self.words_bot_2.setText(_translate("MainWindow", " Нужно как можно быстрее решить пример"))
        self.words_user_2.setPlainText(_translate("MainWindow", ""))
        user_name, ok = QtWidgets.QInputDialog.getText(MainWindow, 'Минуточку...', 'Введите имя:')
        self.user_name = user_name
        if self.user_name == '':
            self.user_name = 'Незнакомец'
        self.answer_button_2.setText(_translate("MainWindow", "отправить"))
        self.task.setText(_translate("MainWindow", ""))
        self.label.setText(_translate("MainWindow", "Количество примеров"))
        self.label_2.setText(_translate("MainWindow", "5            10            15"))
        self.time_2.setText(_translate("MainWindow", "Таймер:"))
        self.time_1.setText(_translate("MainWindow", "Таймер:"))
        self.rating1.setText(_translate("MainWindow", ""))
        self.answer_us.setText(_translate("MainWindow", "Ответ:"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.average), _translate("MainWindow", "medium"))

        self.words_bot_3.setText(_translate("MainWindow", "Нужно найти одинаковые картинки"))
        self.label_3.setText(_translate("MainWindow", "Время для решения"))
        self.time_3.setText(_translate("MainWindow", "Таймер:"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), _translate("MainWindow", "hard "))

        self.label_7.setText(_translate("MainWindow", "  8           19            30"))

        self.answer_button_2.setEnabled(False)
        self.words_user_2.setEnabled(False)

    def start_1(self):
        mini = 0.1
        maxi = 1.5
        current1 = (self.time_slider.value() * (maxi - mini)) / 100 + mini

        colors = ['red', 'blue', 'purple', 'green', 'orange', 'black']
        random.shuffle(colors)
        self.answer_start.setEnabled(False)
        self.answer_button.setEnabled(False)

        for i in range(1, 7):
            getattr(self, 'comboBox_' + str(i)).setEnabled(False)

        for i in colors:
            self.color.setStyleSheet("background-color:" + i + ";")
            QtTest.QTest.qWait(int(current1 * 1000))
        self.color.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")
        self.answer_right_color = colors
        self.answer_start.setEnabled(True)
        self.answer_button.setEnabled(True)
        self.time_start1 = datetime.now()
        for i in range(1, 7):
            getattr(self, 'comboBox_' + str(i)).setEnabled(True)

    def show_popup(self):
        rand_popup = random.randint(3, 4)
        if 4 == 4:
            phrases = ['Хей, продолжай в том же духе', 'А ты знал, что счёт в уме тоже сильно развивает память?',
                       'Если ты сможешь проходить все игры на максимальной сложности, то уверен, у тебя не будет проблем '
                       'с запоминанием стихов', 'Тренируйся чаще', 'Хочешь, расскажу кое-что интересное? Всем нравятся '
                                                                   'трогательные и милые картинки. Просматривая такие фото, мы не только поднимаем себе настроение, '
                                                                   'но и повышаем уровень концентрации внимания',
                       'Сыграем еще раз?', 'А ты показываешь восхитительные '
                                           'результаты :3', 'Молодец~', 'Я так горжусь тобой', 'Отличная работа',
                       'Чем лучше память, тем '
                       'быстрее работает интеллект', 'Важную роль память играет в учебной работе, в процессе которой '
                                                     'учащиеся должны запоминать большое количество информации~',
                       'Скоро у тебя и проблем с запоминанием '
                       'исторических дат не будет~',
                       'Помнишь дату Первой мировой, Второй мировой и Отечественной войны? '
                       'Если нет, то \nПервая мировая война - 1914 г. – 1918 г.\nВторая мировая война - 1939-1945\n'
                       'Отечественная война - 1812 г.']
            self.popup = QtWidgets.QLabel('', flags=QtCore.Qt.ToolTip)
            self.popup.setGeometry(QtCore.QRect(650, 280, 300, 400))
            self.popup.setStyleSheet('background-image: url("fox1.png"); border: 2px solid black;')
            self.popup2 = QtWidgets.QLabel('', flags=QtCore.Qt.ToolTip)
            font = QtGui.QFont()
            font.setFamily("Comic Sans MS")
            font.setPointSize(14)
            self.popup2.setStyleSheet('border: 2px solid black;')
            self.popup2.setFont(font)
            self.popup2.setGeometry(QtCore.QRect(950, 280, 320, 400))
            self.popup2.setText(random.choices(phrases)[0])
            self.popup2.setWordWrap(True)
            self.popup2.show()
            self.popup.show()
            QtTest.QTest.qWait(int(10000))
            self.popup.close()
            self.popup2.close()
            
    def check_color(self):
        global rating_score_all
        rating_score = list(filter(lambda x: x['game'] == '1', rating_score_all))
        time_end1 = datetime.now()
        list_color_user = []
        colors = self.answer_right_color
        color_right = []
        dictionary_colors = {'red': 'Красный', 'blue': 'Синий', 'purple': 'Фиолетовый', 'green': 'Зелёный',
                             'orange': 'Оранжевый', 'black': 'Чёрный'}

        for i in range(1, 7):
            list_color_user.append(getattr(self, 'comboBox_' + str(i)).currentText())

        for i in range(6):
            color_right.append(dictionary_colors[colors[i]])
        l = 0
        for i in range(6):
            if color_right[i] == list_color_user[i]:
                l += 1

        self.words_bot.setAlignment(QtCore.Qt.AlignHCenter)
        self.words_bot.setStyleSheet(
            "background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
            "border-color: rgb(99, 200, 161); padding: 15 px")
        current_score = round((time_end1 - self.time_start1).total_seconds(), 3)
        self.time_1.setText("Таймер: " + str(current_score))

        if l == 6:
            self.words_bot.setText("Победа!")
            self.answer_button.setEnabled(False)
            rating_score_all = rating.read()
            bad_results = len(list(filter(lambda x: float(x['score']) > current_score, rating_score)))
            if len(rating_score) != 0:
                bad_results *= 100 // len(rating_score)
            else:
                bad_results = 100
            self.rating1.setText("Вы лучше, чем " + str(bad_results) + "%")
            rating_score.append({'name': self.user_name, 'score': current_score, 'game': 1})
            rating.write(rating_score + list(filter(lambda x: x['game'] != '1', rating_score_all)))
            self.show_popup()
        else:
            self.words_bot.setText("Попробуйте ещё раз!")

    def func_math(self):
        self.errors = 0
        mini1 = 5
        maxi1 = 16
        current = (self.horizontalSlider.value() * (maxi1 - mini1)) // 100 + mini1
        self.count = current
        self.time_start2 = datetime.now()
        self.current = current
        self.answer_start2.setEnabled(False)
        self.answer_button_2.setEnabled(True)
        self.func_task()

    def answer_task(self):
        global rating_score_all
        if str(self.answer_user.toPlainText()) != str(self.res):
            self.errors += 1

        self.current -= 1
        if self.current == 0:
            time_end2 = datetime.now()
            current_score = round((time_end2 - self.time_start2).total_seconds() / float(self.count), 3)

            self.answer_start2.setEnabled(True)
            self.answer_button_2.setEnabled(False)

            if self.errors >= 3:
                self.words_bot_2.setText("Попробуйте пройти тест ещё раз, вы совершили много ошибок")
                self.time_2.setText('Таймер: ' + str(current_score))
                self.rating2.setText("")
            else:
                rating_score_all = rating.read()
                rating_score = list(filter(lambda x: x['game'] == '2', rating_score_all))
                bad_results = len(list(filter(lambda x: float(x['score']) > current_score, rating_score)))
                if len(rating_score) != 0:
                    bad_results *= 100 // len(rating_score)
                else:
                    bad_results = 100

                self.words_bot_2.setAlignment(QtCore.Qt.AlignHCenter)
                self.words_bot_2.setStyleSheet("background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
"border-color: rgb(99, 200, 161); padding: 15 px; padding-right: 240 px")
                self.words_bot_2.setText("Победа!")
                self.time_2.setText('Таймер: ' + str(current_score))
                self.rating2.setText("Вы лучше, чем " + str(bad_results) + "% пользователей")
                rating_score.append({'name': self.user_name, 'score': current_score, 'game': 2})
                rating.write(rating_score + list(filter(lambda x: x['game'] != '2', rating_score_all)))

                self.show_popup()
        else:
            self.func_task()

    def func_task(self):
        op = ['*', '+', '-', '/']
        symbol = random.choice(op)
        if symbol == op[0]:
            a1 = random.randint(10, 15)
            a2 = random.randint(3, 45)
            self.task.setText(str(a1) + " * " + str(a2))
            self.res = a1 * a2
        elif symbol == op[1]:
            a1 = random.randint(25, 250)
            a2 = random.randint(25, 200)
            self.task.setText(str(a1) + " + " + str(a2))
            self.res = a1 + a2
        elif symbol == op[2]:
            a1 = random.randint(10, 150)
            a2 = random.randint(10, 150)
            self.task.setText(str(max(a1, a2)) + " - " + str(min(a1, a2)))
            self.res = max(a1, a2) - min(a1, a2)
        else:
            a1 = random.randint(15, 60)
            a2 = random.randint(20, 100)
            while (a1 == a2) or (max(a1, a2) % min(a1, a2) != 0):
                a1 = random.randint(15, 60)
                a2 = random.randint(20, 150)
            self.res = max(a1, a2) // min(a1, a2)
            self.task.setText(str(max(a1, a2)) + " / " + str(min(a1, a2)))

    """Старт игры с карточками"""    
    def start_card_game(self):
        min_time = 8
        max_time = 31
        current_time = (self.horizontalSlider_2.value() * (max_time - min_time)) / 100 + min_time # определяем время от 20 до 60 секунд

        self.card_game_time = current_time # отведенное время для игры

        self.answer_start3.setEnabled(False) # Кнопка старта блокируется

        # запуск показа карточек на пару секунд
        colors = ['red', 'blue', 'purple', 'green', 'orange', 'black'] # названия цветов
        self.card_game_state = []

        for color in colors:
            # определяем пару одинаковых карточек 
            first = Card(color)
            second = Card(color)
            
            # карточки ссылаются друг на друга
            first.pair = second
            second.pair = first

            self.card_game_state.append(first)
            self.card_game_state.append(second)
        
        random.shuffle(self.card_game_state) # перемешиваем карточки

        # показываем на карточки на пару сек
        for i in range(len(self.card_game_state)):
            getattr(self, 'photo_' + str(i + 1)).setStyleSheet("background-color:" + self.card_game_state[i].color + ";")

        QtTest.QTest.qWait(int(2000)) # можно увеличить секунды
        
        # прячем все карточки
        for i in range(len(self.card_game_state)):
            getattr(self, 'photo_' + str(i + 1)).setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")

        self.card_in_game = True # игра началась
        self.time_start3 = datetime.now()


    """Нажатие на карточку"""    
    def click_photo(self, i):
        source = None # Карточка по которой нажали

        if len(self.card_game_state) > 0:
            source = self.card_game_state[i]

        if not self.card_in_game or source.opened: # игра не началась или карточка уже открыта
            return

        source.opened = True # карточка открыта
        getattr(self, 'photo_' + str(i + 1)).setStyleSheet("background-color:" + source.color + ";") # раскрытие - показ цвета

        if self.chosen_card: # второе нажатие
            self.card_in_game = False # прекращаем обрабатывать нажатия на карточки
            game_ended = self.close_cards(self.chosen_card.pair == source) # game_ended - все карточки открыты

            if game_ended: # если игра закончилась
                time_end = datetime.now()
                current_score = round((time_end - self.time_start3).total_seconds(), 3) # текущий рейтинг (время)
                self.end_card_game(current_score)
                self.answer_start3.setEnabled(True) # Кнопка старта разблокируется
            else:
                self.card_in_game = True # продолжаем обрабатывать нажатия

            self.chosen_card = None
        else:
            self.chosen_card = source # выбрана карточка (первое нажатие)


    """Закрыть карты"""
    def close_cards(self, guessed):
        if not guessed:
            QtTest.QTest.qWait(int(1000))

        if all(map(lambda x: x.opened, self.card_game_state)):
            return True

        for i in range(len(self.card_game_state)):
            card = self.card_game_state[i]

            if not (card.opened and card.pair.opened):
                card.opened = card.pair.opened = False
                getattr(self, 'photo_' + str(i + 1)).setStyleSheet("background-color:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(157, 62, 213, 147));")

    def end_card_game(self, current_score):
        if self.card_game_time < current_score: # поражение
            self.words_bot_3.setStyleSheet( "background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
                    "border-color: rgb(99, 200, 161); padding-right: 240 px")
            self.words_bot_3.setText("  Поражение, вам не удалось пройти игру \n                  за " + str(round(self.card_game_time, 2)) + " секунд")
            self.time_3.setText('Таймер: ' + str(current_score))
            return

        # ура, победа!
        global rating_score_all
        rating_score_all = rating.read()
        
        rating_score = list(filter(lambda x: x['game'] == '3', rating_score_all))  # рейтинг по 3 игре
        bad_results = len(list(filter(lambda x: float(x['score']) > current_score, rating_score)))  # результаты, которые хуже текущего

        if len(rating_score) != 0:
            bad_results *= 100 // len(rating_score)
        else:
            bad_results = 100

        self.words_bot_3.setAlignment(QtCore.Qt.AlignHCenter)
        self.words_bot_3.setStyleSheet("background-color: qlineargradient(spread:repeat, x1:0, y1:0, x2:1, y2:0, stop:1 rgba(156, 255, 168, 153));\n"
"border-color: rgb(99, 200, 161); padding: 8 px; padding-right: 280 px")
        self.words_bot_3.setText("Победа! Вы лучше, чем " + str(bad_results) + "% пользователей")

        self.time_3.setText('Таймер: ' + str(current_score))

        # сохраняем результат
        rating_score.append({'name': self.user_name, 'score': current_score, 'game': 3})
        rating.write(rating_score + list(filter(lambda x: x['game'] != '3', rating_score_all)))

        self.show_popup()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
