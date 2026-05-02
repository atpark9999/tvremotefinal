from PyQt6.QtWidgets import QMainWindow
from gui import Ui_MainWindow
from television import Television


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """
        Innitialize the GUI and connect buttons to logic 
        """
        super().__init__()
        self.setupUi(self)


        self.tv = Television()


        self.powerbutton.clicked.connect(lambda: self.click_power())
        self.mutebutton.clicked.connect(lambda: self.click_mute())
        self.channelup.clicked.connect(lambda: self.click_channel_up())
        self.channeldown.clicked.connect(lambda: self.click_channel_down())


        self.volumeslider.valueChanged.connect(lambda: self.click_volume())

        self.update_ui()

    def click_power(self) -> None:
        """Handles power button """
        self.tv.power()
        self.update_ui()

    def click_mute(self) -> None:
        """Handles mute button """
        self.tv.mute()
        self.update_ui()

    def click_channel_up(self) -> None:
        """Handles channel up button """
        self.tv.channel_up()
        self.update_ui()

    def click_channel_down(self) -> None:
        """Handles channel down button """
        self.tv.channel_down()
        self.update_ui()

    def click_volume(self) -> None:
        """Handels the volume slider"""
        current_val = self.volumeslider.value()

        if current_val > self.tv.get_volume():
            self.tv.volume_up()
        elif current_val < self.tv.get_volume():
            self.tv.volume_down()
        self.update_ui()

    def update_ui(self) -> None:
        """
        Updates text at the top to reflect the current state
        Also includes exeption handling for runtime errors
        """
        try:
            self.powerlabel.setText(f"Power = {self.tv.get_status()}")
            self.channellabel.setText(f"Channel = {self.tv.get_channel()}")
            self.volumelabel.setText(f"Volume = {self.tv.get_volume()}")

            self.volumeslider.setValue(self.tv.get_volume())
        except Exception as e:
            print(f"Runtime error updating interface: {e}")