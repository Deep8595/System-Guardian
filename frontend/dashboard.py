from frontend.graphs import LiveGraph

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout

from backend.cpu_monitor import get_cpu_usage
from backend.memory_monitor import get_memory_usage
from backend.disk_monitor import get_disk_usage
from backend.temperature_monitor import get_cpu_temperature
from backend.network_monitor import get_network_usage


class Dashboard(QWidget):

    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        layout = QVBoxLayout()

        self.cpu_label = QLabel("CPU Usage: 0%")
        self.memory_label = QLabel("RAM Usage: 0%")
        self.disk_label = QLabel("Disk Usage: 0%")
        self.temp_label = QLabel("Temperature: -- °C")
        #self.network_label = QLabel("Network: Upload - 0KB/s , Download - 0KB/s")

        self.cpu_graph = LiveGraph("CPU Usage")
        self.ram_graph = LiveGraph("RAM Usage")
        self.disk_graph = LiveGraph("Disk Usage")
        self.temp_graph = LiveGraph("CPU Temperature")
        # self.network_graph = LiveGraph("Network Status")

        layout.addWidget(self.cpu_label)
        layout.addWidget(self.cpu_graph)

        layout.addWidget(self.memory_label)
        layout.addWidget(self.ram_graph)

        layout.addWidget(self.disk_label)
        layout.addWidget(self.disk_graph)

        layout.addWidget(self.temp_label)
        layout.addWidget(self.temp_graph)

        # layout.addWidget(self.network_label)
        # layout.addWidget(self.network_graph)

        self.setLayout(layout)

        # Timer
        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_stats
        )

        self.timer.start(1000)

        # First update
        self.update_stats()

    def update_stats(self):

        cpu = get_cpu_usage()

        memory = get_memory_usage()

        disk = get_disk_usage()

        temp = get_cpu_temperature()

        network = get_network_usage()

        upload = network["upload"]
        download = network["download"]

        # self.network_label.setText(
        #     f"Network Usage: {upload:.2f} KB/s {download:.2f} KB/s"
        # )

        self.cpu_label.setText(
            f"CPU Usage: {cpu:.1f}%"
        )

        self.memory_label.setText(
            f"RAM Usage: {memory['percent']:.1f}%"
        )

        self.disk_label.setText(
            f"Disk Usage: {disk['percent']:.1f}%"
        )

        self.cpu_graph.update_graph(cpu)

        self.ram_graph.update_graph(
            memory["percent"]
        )

        self.disk_graph.update_graph(
            disk["percent"]
        )


        if temp is not None:

            self.temp_label.setText(
                f"Temperature: {temp:.1f} °C"
            )

            self.temp_graph.update_graph(
                temp
            )