from PyQt6.QtWidgets import QMainWindow, QTabWidget

from frontend.process_tab import ProcessTab
from frontend.dashboard import Dashboard

from frontend.network_view import NetworkTab
from frontend.temperature_tab import TemperatureTab
from frontend.alert_tab import AlertTab



class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Health Monitor")

        self.resize(1000,700)

        self.tabs = QTabWidget()

        self.dashboard = Dashboard(self)
        self.process_tab = ProcessTab()

        self.network_tab = NetworkTab()
        self.temperature_tab = TemperatureTab()
        self.alert_tab = AlertTab()


        self.tabs.addTab(
            self.dashboard,
            "Dashboard"
        )

        self.tabs.addTab(
            self.process_tab,
            "Processes"
        )

        self.tabs.addTab(
            self.temperature_tab,
            "Temperature"
        )

        self.tabs.addTab(
            self.network_tab,
            "Network"
        )

        self.tabs.addTab(
            self.alert_tab,
            "Alerts"
        )

        self.setCentralWidget(self.tabs)