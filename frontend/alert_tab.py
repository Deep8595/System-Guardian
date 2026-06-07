from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView
)

from PyQt6.QtCore import QTimer, QTime
from PyQt6.QtGui import QColor

from backend.cpu_monitor import get_cpu_usage
from backend.memory_monitor import get_memory_usage
from backend.disk_monitor import get_disk_usage


class AlertTab(QWidget):

    CPU_WARNING = 80
    CPU_CRITICAL = 90

    RAM_WARNING = 80
    RAM_CRITICAL = 90

    DISK_WARNING = 85
    DISK_CRITICAL = 95

    def __init__(self):
        super().__init__()

        self.last_state = "NORMAL"

        layout = QVBoxLayout()

        # ==========================
        # Summary Labels
        # ==========================

        summary_layout = QHBoxLayout()

        self.cpu_status = QLabel("CPU: Normal")
        self.ram_status = QLabel("RAM: Normal")
        self.disk_status = QLabel("Disk: Normal")

        summary_layout.addWidget(self.cpu_status)
        summary_layout.addWidget(self.ram_status)
        summary_layout.addWidget(self.disk_status)

        layout.addLayout(summary_layout)

        # ==========================
        # Buttons
        # ==========================

        button_layout = QHBoxLayout()

        self.clear_btn = QPushButton("Clear Alerts")
        self.clear_btn.clicked.connect(self.clear_alerts)

        button_layout.addWidget(self.clear_btn)

        layout.addLayout(button_layout)

        # ==========================
        # Alert Table
        # ==========================

        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "Severity",
            "Time",
            "Component",
            "Message"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setAlternatingRowColors(True)

        layout.addWidget(self.table)

        self.setLayout(layout)

        # ==========================
        # Timer
        # ==========================

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_alerts
        )

        self.timer.start(3000)

    # ==================================
    # Add Alert
    # ==================================

    def add_alert(self, severity, component, message):

        row = self.table.rowCount()

        self.table.insertRow(row)

        current_time = QTime.currentTime().toString(
            "HH:mm:ss"
        )

        self.table.setItem(
            row, 0,
            QTableWidgetItem(severity)
        )

        self.table.setItem(
            row, 1,
            QTableWidgetItem(current_time)
        )

        self.table.setItem(
            row, 2,
            QTableWidgetItem(component)
        )

        self.table.setItem(
            row, 3,
            QTableWidgetItem(message)
        )

        if severity.startswith("🔴"):
            color = QColor("#ff4d4d")

        elif severity.startswith("🟡"):
            color = QColor("#ffaa00")

        else:
            color = QColor("#00ff88")

        for col in range(4):
            self.table.item(row, col).setForeground(color)

        self.table.scrollToBottom()

    # ==================================
    # Update Alerts
    # ==================================

    def update_alerts(self):

        cpu = get_cpu_usage()

        ram_info = get_memory_usage()
        ram = ram_info["percent"]

        disk_info = get_disk_usage()
        disk = disk_info["percent"]

        # Update Status Labels

        self.cpu_status.setText(
            f"CPU: {cpu:.1f}%"
        )

        self.ram_status.setText(
            f"RAM: {ram:.1f}%"
        )

        self.disk_status.setText(
            f"Disk: {disk:.1f}%"
        )

        current_state = "NORMAL"

        # ======================
        # CPU ALERTS
        # ======================

        if cpu >= self.CPU_CRITICAL:

            current_state = "CPU_CRITICAL"

            if self.last_state != current_state:

                self.add_alert(
                    "🔴 Critical",
                    "CPU",
                    f"CPU usage reached {cpu:.1f}% "
                    f"(Threshold {self.CPU_CRITICAL}%)"
                )

        elif cpu >= self.CPU_WARNING:

            current_state = "CPU_WARNING"

            if self.last_state != current_state:

                self.add_alert(
                    "🟡 Warning",
                    "CPU",
                    f"CPU usage at {cpu:.1f}% "
                    f"(Threshold {self.CPU_WARNING}%)"
                )

        # ======================
        # RAM ALERTS
        # ======================

        elif ram >= self.RAM_CRITICAL:

            current_state = "RAM_CRITICAL"

            if self.last_state != current_state:

                self.add_alert(
                    "🔴 Critical",
                    "Memory",
                    f"RAM usage reached {ram:.1f}% "
                    f"(Threshold {self.RAM_CRITICAL}%)"
                )

        elif ram >= self.RAM_WARNING:

            current_state = "RAM_WARNING"

            if self.last_state != current_state:

                self.add_alert(
                    "🟡 Warning",
                    "Memory",
                    f"RAM usage at {ram:.1f}% "
                    f"(Threshold {self.RAM_WARNING}%)"
                )

        # ======================
        # DISK ALERTS
        # ======================

        elif disk >= self.DISK_CRITICAL:

            current_state = "DISK_CRITICAL"

            if self.last_state != current_state:

                self.add_alert(
                    "🔴 Critical",
                    "Disk",
                    f"Disk usage reached {disk:.1f}% "
                    f"(Threshold {self.DISK_CRITICAL}%)"
                )

        elif disk >= self.DISK_WARNING:

            current_state = "DISK_WARNING"

            if self.last_state != current_state:

                self.add_alert(
                    "🟡 Warning",
                    "Disk",
                    f"Disk usage at {disk:.1f}% "
                    f"(Threshold {self.DISK_WARNING}%)"
                )

        # ======================
        # RECOVERY MESSAGE
        # ======================

        if current_state == "NORMAL":

            if self.last_state != "NORMAL":

                self.add_alert(
                    "🟢 Info",
                    "System",
                    (
                        f"System recovered. "
                        f"CPU={cpu:.1f}% | "
                        f"RAM={ram:.1f}% | "
                        f"Disk={disk:.1f}%"
                    )
                )

        self.last_state = current_state

    # ==================================
    # Clear Alerts
    # ==================================

    def clear_alerts(self):

        self.table.setRowCount(0)