from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox
)

from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QFont

from frontend.graphs import LiveGraph

from backend.network_monitor import (
    get_network_usage
)


class NetworkTab(QWidget):

    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout()

        # =========================
        # Status Section
        # =========================

        status_box = QGroupBox("Network Status")

        status_layout = QHBoxLayout()

        self.upload_label = QLabel("⬆ Upload: 0 KB/s")
        self.download_label = QLabel("⬇ Download: 0 KB/s")

        self.upload_label.setFont(
            QFont("Arial", 12)
        )

        self.download_label.setFont(
            QFont("Arial", 12)
        )

        status_layout.addWidget(
            self.upload_label
        )

        status_layout.addWidget(
            self.download_label
        )

        status_box.setLayout(
            status_layout
        )

        # =========================
        # Upload Graph
        # =========================

        upload_box = QGroupBox(
            "Upload Speed"
        )

        upload_layout = QVBoxLayout()

        self.upload_graph = LiveGraph(
            "Upload (KB/s)"
        )

        upload_layout.addWidget(
            self.upload_graph
        )

        upload_box.setLayout(
            upload_layout
        )

        # =========================
        # Download Graph
        # =========================

        download_box = QGroupBox(
            "Download Speed"
        )

        download_layout = QVBoxLayout()

        self.download_graph = LiveGraph(
            "Download (KB/s)"
        )

        download_layout.addWidget(
            self.download_graph
        )

        download_box.setLayout(
            download_layout
        )

        # =========================
        # Add Widgets
        # =========================

        main_layout.addWidget(
            status_box
        )

        main_layout.addWidget(
            upload_box
        )

        main_layout.addWidget(
            download_box
        )

        self.setLayout(
            main_layout
        )

        # =========================
        # Timer
        # =========================

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_network
        )

        self.timer.start(1000)

        self.update_network()

    # =============================
    # Update Network
    # =============================

    def update_network(self):

        try:

            network = get_network_usage()

            upload = network.get(
                "upload", 0
            )

            download = network.get(
                "download", 0
            )

            self.upload_label.setText(
                f"⬆ Upload: {upload:.2f} KB/s"
            )

            self.download_label.setText(
                f"⬇ Download: {download:.2f} KB/s"
            )

            self.upload_graph.update_graph(
                upload
            )

            self.download_graph.update_graph(
                download
            )

        except Exception as e:

            self.upload_label.setText(
                "Upload: Error"
            )

            self.download_label.setText(
                "Download: Error"
            )

            print(
                f"Network Error: {e}"
            )