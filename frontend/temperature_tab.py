from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import QTimer

from frontend.graphs import LiveGraph
from backend.temperature_monitor import get_cpu_temperature


class TemperatureTab(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.temp_label = QLabel(
            "CPU Temperature: -- °C"
        )

        self.temp_graph = LiveGraph(
            "CPU Temperature"
        )

        layout.addWidget(
            self.temp_label
        )

        layout.addWidget(
            self.temp_graph
        )

        self.setLayout(layout)

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_temperature
        )

        self.timer.start(1000)

    def update_temperature(self):

        temp = get_cpu_temperature()

        if temp is not None:

            self.temp_label.setText(
                f"CPU Temperature: {temp:.1f} °C"
            )

            self.temp_graph.update_graph(
                temp
            )