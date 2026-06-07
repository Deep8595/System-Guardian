from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)

from PyQt6.QtCore import QTimer

from backend.process_manager import get_processes


class ProcessTab(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "PID",
            "NAME",
            "CPU %",
            "RAM %"
        ])

        layout.addWidget(self.table)

        self.setLayout(layout)

        # Load processes immediately
        self.update_processes()

        # Auto refresh every 3 seconds
        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_processes
        )

        self.timer.start(3000)

    def update_processes(self):

        processes = get_processes()

        # Sort by CPU usage
        processes.sort(
            key=lambda p: p["cpu_percent"],
            reverse=True
        )

        self.table.setRowCount(
            len(processes)
        )

        for row, process in enumerate(processes):

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(
                    str(process["pid"])
                )
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(
                    str(process["name"])
                )
            )

            self.table.setItem(
                row,
                2,
                QTableWidgetItem(
                    str(process["cpu_percent"])
                )
            )

            self.table.setItem(
                row,
                3,
                QTableWidgetItem(
                    f"{process['memory_percent']:.2f}"
                )
            )

        self.table.resizeColumnsToContents()